> **Why this is on your resume:** "PostgreSQL hosted on AWS" at PrimaThink and the "Supabase PostgreSQL ... one staff post shows on web and Capacitor app" feature at Community Dreams. Know how a schema is designed and how Supabase security works.

## 1. Designing a schema

**Primary key:** uniquely identifies a row (`id`). **Foreign key:** a column that points to another table's primary key, so the database refuses orphan rows.

**Normalization in plain words:** store each fact **once**.

- Bad: a `donations` table that repeats the donor's name and phone on every row. Change a phone number and you must update 50 rows.
- Good: `donors` holds the name/phone once, `donations` stores only `donor_id`.

Rules of thumb (1NF → 3NF): one value per cell, no repeating groups, and every non-key column depends on **the key, the whole key, and nothing but the key**. Normalize first for correctness. **Denormalize** (duplicate on purpose) only when you have measured a read-speed problem.

Relationships: one-to-many (one hospital, many donations → foreign key on the "many" side) · many-to-many (needs a **join table**).

Useful choices: `TIMESTAMPTZ` for times, `NUMERIC` for money, `CHECK` constraints for rules, `NOT NULL` by default, `UNIQUE` where duplicates are wrong.

## 2. Indexes

An **index** is a sorted side-structure (a B-tree by default) that lets the database find rows without scanning the whole table, like a book's index.

```sql
CREATE INDEX idx_donations_hospital_date ON donations (hospital_id, donated_on);
```

- **Speeds up:** `WHERE`, `JOIN`, `ORDER BY` on the indexed columns.
- **Costs:** extra disk space, and **every INSERT/UPDATE/DELETE must also update the index**, so writes get slower.
- **Composite index order matters:** `(hospital_id, donated_on)` helps queries filtering on `hospital_id`, or `hospital_id` + `donated_on`. It does **not** help a query filtering only on `donated_on`.
- Primary keys and `UNIQUE` columns are indexed automatically. Foreign keys are **not**, so index them if you join or filter on them.
- An index isn't used if the table is tiny, the query returns most rows, or you wrap the column in a function (`WHERE LOWER(name) = ...` needs an expression index).

### Reading EXPLAIN

```sql
EXPLAIN ANALYZE
SELECT * FROM donations WHERE hospital_id = 3 AND donated_on > '2026-11-01';
```

Look for: **Seq Scan** (reads the whole table) vs **Index Scan / Index Only Scan** (uses an index); the estimated vs actual row counts; and the total time. A Seq Scan on a big table with a selective filter usually means a missing index.

## 3. Transactions and ACID

A **transaction** groups statements so they succeed or fail **together**.

```sql
BEGIN;
UPDATE inventory SET units = units - 2 WHERE hospital_id = 3 AND blood_type = 'O-';
INSERT INTO transfers (hospital_id, blood_type, units) VALUES (3, 'O-', 2);
COMMIT;        -- or ROLLBACK; if anything went wrong
```

**ACID:**
- **A**tomic: all or nothing.
- **C**onsistent: constraints always hold after the transaction.
- **I**solated: concurrent transactions don't see each other's half-finished work.
- **D**urable: once committed, it survives a crash.

Why it matters for a blood bank: two nurses reserving the last unit at the same time must not both succeed (use a row lock `SELECT ... FOR UPDATE` or an atomic `UPDATE ... WHERE units >= 2`).

**Migrations:** versioned scripts (`001_create_tables.sql`, `002_add_index.sql`) so every environment's schema changes the same way. Never edit the production schema by hand.

## 4. Supabase

**Supabase = hosted PostgreSQL + extras:**

- **Auto-generated REST API** (via PostgREST) for every table.
- **Auth** (email, OAuth) that issues JWTs.
- **Realtime:** subscribe to table changes.
- **Storage** for files, **Edge Functions** for server code.

Your client library (`@supabase/supabase-js`) works the same in the website and the Capacitor app:

```ts
import { createClient } from "@supabase/supabase-js";
const supabase = createClient(SUPABASE_URL, SUPABASE_ANON_KEY);

// read (the website and the app run the SAME code)
const { data, error } = await supabase
  .from("events")
  .select("id, title, starts_at")
  .order("starts_at");

// staff publish
await supabase.from("events").insert({ title: "Reggae Night", starts_at: "2026-12-31T20:00:00Z" });
```

### Row Level Security (RLS)

Because the browser talks to the database through the API, **the database itself must enforce who can do what**. RLS puts a policy on each table:

```sql
ALTER TABLE events ENABLE ROW LEVEL SECURITY;

-- anyone can read published events
CREATE POLICY "public read" ON events
  FOR SELECT USING (published = true);

-- only logged-in staff can create
CREATE POLICY "staff insert" ON events
  FOR INSERT TO authenticated
  WITH CHECK ( EXISTS (SELECT 1 FROM staff WHERE staff.user_id = auth.uid()) );
```

Key facts:
- With RLS **on and no policy**, nobody can read or write (through the API).
- `auth.uid()` returns the logged-in user's ID from the token.
- The **anon key** is safe to ship in the client **only because RLS protects the data**. The **service role key bypasses RLS**, so it must **never** go in browser or app code.

### The Mello FM story, in one breath

One `events` table. Staff add a post through an admin screen (insert allowed by an RLS policy). Both the React website and the Capacitor app read the same table with the same query, so one post appears on both. Optional: Realtime pushes new posts without a refresh.

## Interview traps

- "Add an index to everything" is wrong: indexes slow writes and use space.
- A foreign key does **not** create an index on the child column.
- Putting the service role key in front-end code is a serious security bug.
- Don't claim Supabase "is" a different database. It is PostgreSQL.

## Check yourself

<details><summary>What does an index cost?</summary>

Disk space and slower writes (each insert/update/delete also maintains the index). It speeds reads on the indexed columns.
</details>

<details><summary>What does <code>Seq Scan</code> in EXPLAIN tell you?</summary>

The database read the whole table. On a large table with a selective filter that often means a missing index.
</details>

<details><summary>What is a transaction, and name two things ACID guarantees?</summary>

A group of statements that commit or roll back together. Atomicity (all or nothing) and durability (committed data survives crashes), or consistency/isolation.
</details>

<details><summary>How can one table serve both a website and a mobile app?</summary>

Both clients call the same Supabase API with the same query. The data lives in one place, and RLS rules apply identically to both.
</details>

<details><summary>What does Row Level Security protect, and what is the danger of the service role key?</summary>

RLS enforces per-row access rules inside the database even though clients talk to it directly. The service role key bypasses RLS, so exposing it gives anyone full access.
</details>

## Build today (hand-written, AI off)

Write the blood-bank schema (donors, hospitals, donations, inventory) in a migration file with sensible constraints. Load ~50k generated rows (write the script yourself), run a hospital+date query with `EXPLAIN ANALYZE`, add the composite index, and run it again to see the plan change. Then in a free Supabase project, create an `events` table with the two RLS policies above and read it from a small React page.
