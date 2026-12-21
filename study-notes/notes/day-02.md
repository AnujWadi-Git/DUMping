> **Why this is on your resume:** "Shipped TypeScript and React features for Mello FM." You need to understand the language itself, not only the framework.

## 1. JavaScript core ideas

**`const` and `let`** are block-scoped. Use `const` by default, `let` when you must reassign. Avoid `var`.

**Functions are values.** You can pass them around, return them, store them.

```js
const add = (a, b) => a + b;          // arrow function
const nums = [1, 2, 3, 4];
nums.map(n => n * 2);                  // [2, 4, 6, 8]  transform each
nums.filter(n => n % 2 === 0);         // [2, 4]        keep some
nums.reduce((sum, n) => sum + n, 0);   // 10            fold to one value
```

**Destructuring, spread, optional chaining** (you will read these everywhere):

```js
const { name, age = 18 } = user;          // pull fields out, with a default
const copy = { ...user, age: 30 };        // copy and override
const city = user.address?.city ?? "n/a"; // ?. stops at null/undefined, ?? is the fallback
```

### Closures

A **closure** is a function that remembers the variables from where it was created, even after that outer function finished.

```js
function makeCounter() {
  let count = 0;                 // private to makeCounter
  return () => ++count;
}
const next = makeCounter();
next(); // 1
next(); // 2   count is still alive, hidden inside the closure
```

Use cases: private state, callbacks, React hooks (they depend on closures).

### `this`

In a normal function, `this` depends on **how it is called**. An **arrow function** doesn't have its own `this`, it uses the surrounding one. That's why arrows are preferred for callbacks.

## 2. Async JavaScript and the event loop

JavaScript runs **one thing at a time** on a single thread. It stays responsive because slow work (network, timers) is handed to the environment, and the result comes back later as a callback.

The loop: run the **call stack** until empty → run all **microtasks** (Promise callbacks) → take **one task** (timer, event) → repeat.

```js
console.log("1");
setTimeout(() => console.log("2"), 0);           // task queue
Promise.resolve().then(() => console.log("3"));  // microtask queue
console.log("4");
// prints: 1, 4, 3, 2
```

Microtasks (promises) always run before the next timer task. This exact example is a common interview question.

### Promises and async/await

`async/await` is just nicer syntax over promises.

```js
async function loadEvents() {
  try {
    const res = await fetch("/api/events");
    if (!res.ok) throw new Error(`HTTP ${res.status}`);   // fetch does NOT reject on 404/500!
    return await res.json();
  } catch (err) {
    console.error(err);
    return [];
  }
}

// Run independent calls in parallel, not one after another:
const [events, venues] = await Promise.all([getEvents(), getVenues()]);
```

Key facts: `await` pauses only **that function**, not the whole program. `Promise.all` fails fast if any promise rejects; `Promise.allSettled` waits for all.

## 3. TypeScript

TypeScript = JavaScript + **types checked before you run**. Types are **erased** at runtime, so they cannot validate data coming from the network.

```ts
interface Event {
  id: number;
  title: string;
  startsAt: string;        // ISO date string
  venue?: string;          // optional
}

function formatTitle(e: Event): string {
  return e.title.toUpperCase();
}
```

**`type` vs `interface`:** nearly interchangeable for objects. Use `interface` for object shapes, `type` for unions and aliases.

**Union types and narrowing**

```ts
type Result = { ok: true; data: Event[] } | { ok: false; error: string };

function show(r: Result) {
  if (r.ok) {
    console.log(r.data.length);   // TS knows `data` exists here
  } else {
    console.log(r.error);         // and `error` exists here
  }
}
```

This pattern is called a **discriminated union**. It makes impossible states impossible.

**Generics** = types that take a parameter:

```ts
function first<T>(items: T[]): T | undefined {
  return items[0];
}
first([1, 2, 3]);      // number | undefined
first(["a", "b"]);     // string | undefined
```

**`unknown` vs `any`:** `any` turns off type checking (avoid it). `unknown` means "I don't know yet", and you must check the type before using it. Use `unknown` for things like parsed JSON.

**Handy utility types:** `Partial<T>` (all fields optional), `Pick<T, "id" | "title">`, `Omit<T, "id">`, `Record<string, number>`.

**`strict` mode** in `tsconfig.json` turns on the checks that make TypeScript worth using (null checks, no implicit any). Always on.

## Interview traps

- "TypeScript stops bugs from bad API data." **No.** Types vanish at runtime. Validate with a library like Zod, or check manually.
- `as Event` (a type assertion) **silences** the compiler, it doesn't make the data correct.
- `==` vs `===`: always use `===`.

## Check yourself

<details><summary>What does the event loop do, and what prints? <code>console.log(1); setTimeout(()=>console.log(2)); Promise.resolve().then(()=>console.log(3)); console.log(4)</code></summary>

Prints 1, 4, 3, 2. Synchronous code first, then microtasks (promise callbacks), then the next timer task.
</details>

<details><summary>What is a closure?</summary>

A function that keeps access to variables from the scope where it was created, even after that scope has returned.
</details>

<details><summary>Why can <code>fetch</code> succeed on a 404?</summary>

`fetch` only rejects on network failure. HTTP error statuses still resolve, so you must check `res.ok`.
</details>

<details><summary><code>unknown</code> vs <code>any</code>?</summary>

`any` disables checks. `unknown` forces you to narrow the type first, so it is safe.
</details>

<details><summary>Why does TypeScript help a team?</summary>

Types document function inputs and outputs, catch mistakes at build time, and make refactors safer, especially in a shared codebase.
</details>

## Build today (hand-written, AI off)

A single page that fetches `https://jsonplaceholder.typicode.com/posts`, shows a "Loading…" state, an error message if it fails, and a list on success. First in plain JavaScript, then convert to TypeScript with an `interface Post`. Add a `Promise.all` that also fetches `/users`.
