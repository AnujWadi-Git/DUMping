> **Why this is on your resume:** "Git and CI/CD" and "shared codebase" appear in every version. Interviewers also use HTTP questions to check you understand the web you build on.

## 1. Git in one mental model

- A **commit** is a snapshot of your whole project plus a pointer to its parent.
- A **branch** is just a movable label pointing at one commit. Creating a branch is nearly free.
- **HEAD** is "where you are now" (usually the tip of your current branch).
- Three places your changes live: **working folder** → `git add` → **staging area** → `git commit` → **repository history**.

The commands you will use 95% of the time:

```bash
git status                     # what changed?
git switch -c fix-login        # create and move to a new branch
git add file.js                # stage a file (git add -p stages piece by piece)
git commit -m "Fix login redirect"
git push -u origin fix-login   # publish the branch, then open a pull request
git pull                       # fetch + merge the latest from the remote
git log --oneline --graph      # see history as a tree
git stash / git stash pop      # put changes aside, bring them back
git restore file.js            # throw away unstaged edits to a file
git revert <commit>            # make a NEW commit that undoes an old one (safe on shared branches)
```

**The team workflow:** branch from `main` → commit small → push → pull request → review → merge → delete branch.

### Merge vs rebase

| | Merge | Rebase |
|---|---|---|
| What it does | Joins two histories with a **merge commit** | **Replays** your commits on top of the target branch |
| History | Keeps the true order, can look tangled | Straight line, looks clean |
| Risk | None, it never rewrites commits | Rewrites commit IDs, so never rebase a branch others already pulled |

Simple rule: **rebase your own local branch to tidy it, merge when joining shared work.**

### Merge conflicts

A conflict happens when two branches changed the **same lines**. Git stops and writes markers into the file:

```text
<<<<<<< HEAD
const timeout = 30;
=======
const timeout = 60;
>>>>>>> fix-login
```

To resolve: edit the file to the version you want (delete the three marker lines), then `git add file` and `git commit` (or `git rebase --continue`). Conflicts are normal, not an error.

## 2. HTTP: how a browser and a server talk

A **request** has: method, URL, headers, optional body. A **response** has: status code, headers, body.

| Method | Meaning | Safe? | Idempotent? |
|---|---|---|---|
| GET | read | yes | yes |
| POST | create / do an action | no | **no** |
| PUT | replace a whole resource | no | yes |
| PATCH | change part of a resource | no | usually not guaranteed |
| DELETE | remove | no | yes |

*Idempotent* = doing it 5 times has the same effect as doing it once. This matters for retries.

**Status codes by family:** 2xx success (200 OK, 201 Created, 204 No Content) · 3xx redirect · 4xx **your** mistake (400 bad request, 401 not logged in, 403 not allowed, 404 not found, 409 conflict, 429 too many requests) · 5xx **server's** mistake (500, 502, 503).

**Headers that matter:** `Content-Type` (what the body is, e.g. `application/json`), `Authorization` (credentials), `Cookie` / `Set-Cookie`, `Cache-Control`.

**Cookies:** the server sends `Set-Cookie: session=abc123`; the browser automatically sends it back on every later request to that site. That is how a server remembers you, since HTTP itself has no memory (it is *stateless*).

**HTTPS** = HTTP wrapped in **TLS**. TLS gives you encryption (nobody can read it in transit) and the server proves its identity with a certificate.

## 3. What happens when you type a URL (the classic question)

1. Browser parses the URL (scheme, host, path).
2. Checks its caches.
3. **DNS** lookup turns `example.com` into an IP address.
4. **TCP** connection opens to that IP (three-way handshake).
5. **TLS** handshake sets up encryption (for https).
6. Browser sends the **HTTP request**.
7. Server (maybe behind a load balancer) runs code, maybe queries a database, returns a **response**.
8. Browser parses HTML, discovers CSS/JS/images, requests those too.
9. Builds the DOM and styles, lays out, paints. JavaScript runs and may fetch more data.

Say these nine steps in order, out loud, in under a minute.

## Interview traps

- "Merge vs rebase" is asked as a way to see if you've worked on a team. Mention the *don't rebase shared branches* rule.
- Don't say "GET is secure". GET is *safe* (no side effects). Secure means HTTPS.
- 401 = "I don't know who you are". 403 = "I know who you are, and you can't."

## Check yourself

<details><summary>What is a branch, really?</summary>

A lightweight pointer to a commit. Making one copies nothing.
</details>

<details><summary>You committed a bug on a shared `main`. What's the safest way to undo it?</summary>

`git revert <commit>`, which adds a new commit that undoes it. Don't rewrite shared history with reset or rebase.
</details>

<details><summary>Why is PUT idempotent and POST not?</summary>

PUT replaces a resource with a given state, so repeating it leaves the same result. POST usually creates something new each time, so repeating it creates duplicates.
</details>

<details><summary>Walk through what happens between typing a URL and seeing the page.</summary>

DNS → TCP → TLS → HTTP request → server work → response → parse HTML → fetch CSS/JS/images → build DOM → layout → paint.
</details>

## Build today (hand-written, AI off)

1. Make a repo with a `main` branch and one file.
2. Create two branches that edit the **same line** differently. Merge both and resolve the conflict yourself.
3. Open your browser's Network tab, load any site, and find: the request method, a status code, a `Set-Cookie` or `Content-Type` header.
