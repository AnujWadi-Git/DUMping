> **Why this is on your resume:** "Node.js and Express REST APIs on PostgreSQL" for the blood bank system. Expect questions on how a request flows through your API and how you handled login.

## 1. Node.js in plain words

Node runs JavaScript **outside the browser** (on Google's V8 engine). It is **single-threaded but non-blocking**: while one request waits for the database, Node serves others. That makes it great for **I/O-heavy** work (APIs, chat) and poor for **CPU-heavy** work (video encoding, big math), because a long calculation blocks everyone.

## 2. Express: routes and middleware

Express is a thin layer that maps **(method, path)** to a function.

```js
import express from "express";
const app = express();
app.use(express.json());                       // middleware: parse JSON bodies into req.body

const donations = [];                          // pretend database

app.get("/donations", (req, res) => {
  res.json(donations);
});

app.get("/donations/:id", (req, res) => {
  const d = donations.find(x => x.id === Number(req.params.id));
  if (!d) return res.status(404).json({ error: "Not found" });
  res.json(d);
});

app.post("/donations", (req, res) => {
  const { donorId, units } = req.body;
  if (!donorId || !Number.isInteger(units) || units <= 0) {
    return res.status(400).json({ error: "donorId and positive integer units required" });
  }
  const d = { id: donations.length + 1, donorId, units };
  donations.push(d);
  res.status(201).json(d);
});

app.listen(3000);
```

### Middleware: the core concept

**Middleware** is a function `(req, res, next)` that runs **before** your route handler. Each one either ends the response or calls `next()` to pass control on. They run **in the order you register them**.

Typical chain: logging → parse JSON → authenticate → validate → route handler → error handler.

```js
function requireAuth(req, res, next) {
  const user = getUserFromToken(req.headers.authorization);
  if (!user) return res.status(401).json({ error: "Login required" });
  req.user = user;           // hand data to later handlers
  next();
}
app.post("/donations", requireAuth, createDonation);
```

**Error-handling middleware** has **four** arguments and goes last:

```js
app.use((err, req, res, next) => {
  console.error(err);
  res.status(500).json({ error: "Something went wrong" });
});
```

In Express 4, errors thrown inside `async` handlers must be passed with `next(err)`. Express 5 forwards rejected promises automatically.

### Validation

Never trust `req.body`. Check types, ranges and required fields on **every** write endpoint (a library like Zod does this well). This also protects the database.

## 3. REST: designing the API

REST is a style: **resources are nouns, HTTP methods are the verbs.**

| Action | Request | Success status |
|---|---|---|
| List | `GET /donations` | 200 |
| Read one | `GET /donations/42` | 200 (404 if missing) |
| Create | `POST /donations` | **201** |
| Replace | `PUT /donations/42` | 200 |
| Partial update | `PATCH /donations/42` | 200 |
| Delete | `DELETE /donations/42` | 204 |

- **PUT vs PATCH:** PUT sends the whole object and replaces it. PATCH sends only the changed fields.
- **Plural nouns, no verbs in URLs:** `/donations`, not `/getDonations`.
- **Nested only when natural:** `GET /hospitals/3/inventory`.
- **Filtering and sorting via query string:** `GET /donations?bloodType=O-&limit=20&offset=40`.
- **Pagination:** *offset* (`limit`/`offset`) is simple but slow and unstable on big or changing tables. *Cursor* (`after=<last id>`) is faster and stable.
- **Consistent error shape:** always `{ "error": "message" }` plus the right status code.
- **Stateless:** each request carries everything needed (token, parameters). The server doesn't remember you between calls.

## 4. Login: sessions vs JWT

**Authentication** = who are you. **Authorization** = what are you allowed to do. Don't mix them up.

**Passwords:** never store them. Store a **salted hash** from a slow algorithm (bcrypt or argon2). On login, hash the attempt and compare.

| | Session cookie | JWT |
|---|---|---|
| What the client holds | A random session ID | A signed token containing the user's claims |
| Where the state lives | **Server** (a store like Redis/DB) | **In the token**, server stays stateless |
| Logging someone out / revoking | Easy: delete the session | Hard until the token expires |
| Scaling | Needs a shared session store | Any server can verify it |
| Good for | Normal web apps | APIs, mobile apps, service to service |

Store tokens in an **httpOnly, Secure, SameSite cookie** when possible. A token in `localStorage` can be stolen by any injected script (XSS).

### CORS in one paragraph

Browsers block a page on `a.com` from calling an API on `b.com` unless the API sends headers (`Access-Control-Allow-Origin`) allowing it. It is a **browser** protection, not a server one. In Express you enable it with the `cors` middleware and list the origins you trust.

## Interview traps

- "REST is stateless" does **not** mean no database. It means no per-client memory on the server between requests.
- Returning `200` with `{ "error": ... }` in the body is a common mistake. Use the right 4xx/5xx code.
- Don't build SQL with string concatenation. Use parameterized queries (`$1`, `$2`) to prevent SQL injection.

## Check yourself

<details><summary>What is middleware, and why does order matter?</summary>

A function that runs before the final handler and can modify the request, end the response, or call `next()`. Order matters because they run in the sequence registered: auth must come before the routes it protects, and the JSON parser before anything that reads `req.body`.
</details>

<details><summary>PUT vs PATCH?</summary>

PUT replaces the whole resource. PATCH changes only the fields you send.
</details>

<details><summary>Sessions vs JWT, and when would you use each?</summary>

Sessions keep state on the server and are easy to revoke, good for standard web apps. JWTs carry signed claims so servers stay stateless, good for APIs and mobile, but harder to revoke before expiry.
</details>

<details><summary>How do you stop SQL injection?</summary>

Parameterized queries (never concatenate user input into SQL), plus validation.
</details>

## Build today (hand-written, AI off)

A CRUD API for `donations` (in an in-memory array first, then Postgres on Day 6): validation, correct status codes, a `requireAuth` middleware that checks a hard-coded token, pagination with `limit` and `offset`, and a final error handler. Test it with `curl` or a REST client, including bad inputs.
