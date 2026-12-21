> **Why this is on your resume:** PostgreSQL appears in two jobs, and "10,000+ donation records" means you queried data. SQL is the most-tested practical skill after coding itself.

Use this sample schema for every example today:

```sql
CREATE TABLE hospitals (id SERIAL PRIMARY KEY, name TEXT NOT NULL, city TEXT);
CREATE TABLE donors    (id SERIAL PRIMARY KEY, name TEXT NOT NULL, blood_type TEXT NOT NULL);
CREATE TABLE donations (
  id          SERIAL PRIMARY KEY,
  donor_id    INT  NOT NULL REFERENCES donors(id),
  hospital_id INT  NOT NULL REFERENCES hospitals(id),
  units       INT  NOT NULL CHECK (units > 0),
  donated_on  DATE NOT NULL
);
```

## 1. The shape of a query

```sql
SELECT   blood_type, COUNT(*) AS donors      -- 5. choose columns
FROM     donors                              -- 1. pick the table
WHERE    blood_type <> 'AB-'                 -- 2. filter ROWS
GROUP BY blood_type                          -- 3. make groups
HAVING   COUNT(*) > 10                       -- 4. filter GROUPS
ORDER BY donors DESC                         -- 6. sort
LIMIT    5;                                  -- 7. cut
```

**Logical order is FROM → WHERE → GROUP BY → HAVING → SELECT → ORDER BY → LIMIT**, not the order you write it. That's why you can't use a `SELECT` alias inside `WHERE`.

**WHERE vs HAVING:** `WHERE` filters rows *before* grouping. `HAVING` filters groups *after* aggregation, so it can use `COUNT`, `SUM`, etc.

## 2. NULL: the thing everyone gets wrong

`NULL` means "unknown", not zero or empty.

- `x = NULL` is **never true**. Use `x IS NULL` / `x IS NOT NULL`.
- `NULL + 5` is `NULL`. Comparisons with NULL give "unknown", which `WHERE` treats as false.
- `COUNT(*)` counts rows. `COUNT(col)` counts rows where `col` is **not null**.
- `SUM`, `AVG`, `MAX` **ignore** NULLs. `COALESCE(x, 0)` gives a fallback.

## 3. Aggregates

```sql
SELECT hospital_id,
       COUNT(*)            AS donation_count,
       SUM(units)          AS total_units,
       ROUND(AVG(units),2) AS avg_units
FROM donations
WHERE donated_on >= CURRENT_DATE - INTERVAL '30 days'
GROUP BY hospital_id;
```

Rule: every column in `SELECT` must either be in `GROUP BY` or inside an aggregate function.

## 4. Joins

A join combines rows from two tables where a condition matches.

```sql
-- INNER JOIN: only rows that match on both sides
SELECT d.name, h.name AS hospital, dn.units
FROM donations dn
JOIN donors d    ON d.id = dn.donor_id
JOIN hospitals h ON h.id = dn.hospital_id;

-- LEFT JOIN: ALL donors, with donation data when it exists (NULL otherwise)
SELECT d.name, dn.donated_on
FROM donors d
LEFT JOIN donations dn ON dn.donor_id = d.id;
```

**Pattern: "find the ones with NO matching row" (anti-join)**

```sql
SELECT d.name
FROM donors d
LEFT JOIN donations dn ON dn.donor_id = d.id
WHERE dn.id IS NULL;          -- donors who never donated
```

**Row counts:** an INNER JOIN can never return rows without a match. A LEFT JOIN returns **at least** one row per left row. A one-to-many join **multiplies** rows (one donor with 5 donations → 5 rows), which is the cause of most double-counting bugs.

## 5. Subqueries and CTEs

A **CTE** (`WITH`) names a step so a long query reads top to bottom.

```sql
WITH recent AS (
  SELECT donor_id, SUM(units) AS units_30d
  FROM donations
  WHERE donated_on >= CURRENT_DATE - 30
  GROUP BY donor_id
)
SELECT d.name, r.units_30d
FROM recent r JOIN donors d ON d.id = r.donor_id
WHERE r.units_30d >= 2
ORDER BY r.units_30d DESC;
```

## 6. Window functions

A window function calculates across a set of related rows **without collapsing them** (unlike `GROUP BY`, which gives one row per group).

```sql
-- Top donor per hospital
SELECT *
FROM (
  SELECT hospital_id, donor_id, SUM(units) AS total,
         ROW_NUMBER() OVER (PARTITION BY hospital_id ORDER BY SUM(units) DESC) AS rn
  FROM donations
  GROUP BY hospital_id, donor_id
) t
WHERE rn = 1;

-- Daily totals with a 7-day rolling average
SELECT donated_on,
       SUM(units) AS daily_units,
       AVG(SUM(units)) OVER (ORDER BY donated_on ROWS BETWEEN 6 PRECEDING AND CURRENT ROW) AS avg_7d
FROM donations
GROUP BY donated_on
ORDER BY donated_on;

-- Compare with previous day
SELECT donated_on, units,
       units - LAG(units) OVER (ORDER BY donated_on) AS change
FROM donations;
```

Parts: `PARTITION BY` = restart per group · `ORDER BY` = order inside the window · `ROWS BETWEEN` = which neighbouring rows to include. `ROW_NUMBER` is unique, `RANK` leaves gaps after ties, `DENSE_RANK` doesn't.

## 7. Changing data

```sql
INSERT INTO donors (name, blood_type) VALUES ('Asha', 'O+');
UPDATE donors SET blood_type = 'A+' WHERE id = 7;     -- ALWAYS include WHERE
DELETE FROM donations WHERE id = 99;                  -- and here
```

**Constraints** are rules the database enforces: `PRIMARY KEY`, `FOREIGN KEY` (the referenced row must exist), `NOT NULL`, `UNIQUE`, `CHECK`.

## Interview traps

- `LEFT JOIN ... WHERE right_table.col = 'x'` quietly turns it into an INNER JOIN, because rows with NULL fail the filter. Put the condition in the `ON` clause instead.
- Joining a "one" table to a "many" table and then `SUM`-ing the "one" side's number double-counts it.
- Integer division: `3/2` is `1` in Postgres. Cast: `3::numeric / 2`.
- `UPDATE`/`DELETE` without `WHERE` changes every row.

## Check yourself

<details><summary>WHERE vs HAVING?</summary>

WHERE filters individual rows before grouping; HAVING filters groups after aggregation.
</details>

<details><summary>INNER JOIN vs LEFT JOIN: which rows are kept?</summary>

INNER keeps only matches on both sides. LEFT keeps every row from the left table and fills the right side with NULL when there is no match.
</details>

<details><summary>What does <code>COUNT(*)</code> vs <code>COUNT(col)</code> do with NULLs?</summary>

`COUNT(*)` counts all rows. `COUNT(col)` skips rows where `col` is NULL.
</details>

<details><summary>How is a window function different from GROUP BY?</summary>

GROUP BY collapses rows into one per group. A window function computes over related rows but keeps every row.
</details>

<details><summary>Write the query: donors who haven't donated in the last 90 days.</summary>

```sql
SELECT d.name
FROM donors d
LEFT JOIN donations dn
  ON dn.donor_id = d.id AND dn.donated_on >= CURRENT_DATE - 90
WHERE dn.id IS NULL;
```
</details>

## Build today (hand-written, AI off)

Install Postgres locally, create the three tables above, and insert at least 30 sample donations by hand or with a small script **you write**. Then write these yourself: daily totals · donors with no donation in 90 days · stock per hospital by blood type · the 7-day rolling average · top donor per hospital with `ROW_NUMBER`. After each one, check the result on 5 rows by hand. Keep practising on pgexercises.com.
