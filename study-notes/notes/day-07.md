> **Why this is on your resume:** "Python and FastAPI" (voice assistant), "Git and CI/CD that cut bug fix time from two days to four hours," and "PostgreSQL hosted on AWS."

## 1. FastAPI

FastAPI is a Python web framework built on **type hints**. You declare the shape of inputs and outputs, and it gives you validation, JSON conversion, and interactive docs for free.

```python
from fastapi import FastAPI, HTTPException, Depends, BackgroundTasks
from pydantic import BaseModel, Field

app = FastAPI()

class DonationIn(BaseModel):                       # request body shape
    donor_id: int
    units: int = Field(gt=0, le=4)                 # validated automatically

class DonationOut(DonationIn):
    id: int

DB: dict[int, DonationOut] = {}

@app.post("/donations", response_model=DonationOut, status_code=201)
async def create_donation(body: DonationIn):
    d = DonationOut(id=len(DB) + 1, **body.model_dump())
    DB[d.id] = d
    return d

@app.get("/donations/{donation_id}", response_model=DonationOut)
async def get_donation(donation_id: int):          # path param, converted to int
    if donation_id not in DB:
        raise HTTPException(status_code=404, detail="Not found")
    return DB[donation_id]

@app.get("/donations")
async def list_donations(limit: int = 20, offset: int = 0):   # query params with defaults
    return list(DB.values())[offset: offset + limit]
```

Run it: `uvicorn main:app --reload`. Open `/docs` for automatic, clickable API documentation.

Key ideas:
- **Pydantic models** validate input. Bad input returns **422** with a clear error, with no code from you.
- **`async def`** handlers can `await` I/O (database, HTTP calls) without blocking other requests. Plain `def` handlers run in a thread pool. Don't call blocking code (like `requests.get` or a slow computation) inside `async def`, since it blocks the whole event loop.
- **Dependency injection:** `Depends(...)` lets you share logic (DB connection, current user) across routes.

```python
async def get_current_user(token: str = Header(...)):
    user = verify(token)
    if not user:
        raise HTTPException(401, "Login required")
    return user

@app.get("/me")
async def me(user = Depends(get_current_user)):
    return user
```

- **Background tasks:** `BackgroundTasks` runs a small job after the response is sent (send an email). For heavy or must-not-lose work, use a real job queue (Day 8).

**FastAPI vs Flask:** FastAPI is async-first, validates with types, and generates docs. Flask is simpler and older, with validation left to you.

## 2. CI/CD

- **Continuous Integration (CI):** every push/PR automatically builds the code and runs the tests. Goal: find breakage within minutes, while the change is small and fresh.
- **Continuous Delivery:** every passing change is ready to release at the push of a button.
- **Continuous Deployment:** every passing change goes to production **automatically**.

A GitHub Actions workflow (`.github/workflows/ci.yml`):

```yaml
name: CI
on:
  pull_request:
  push:
    branches: [main]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with: { node-version: 20 }
      - run: npm ci
      - run: npm test

  deploy:
    needs: test                       # only runs if tests pass
    if: github.ref == 'refs/heads/main'
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: ./deploy.sh
        env:
          DEPLOY_KEY: ${{ secrets.DEPLOY_KEY }}   # never hard-code secrets
```

### Why CI/CD cuts bug-fix time (how to explain "two days → four hours")

Don't just say "automation". Give the mechanism:
1. Tests run automatically, so a fix is verified in minutes instead of by hand.
2. Deploys are scripted, so shipping a fix is one merge, not a manual checklist.
3. Small changes are easier to review and to roll back.

**Be ready to say:** what exactly was measured (report → fix live?), what the manual process had been, and what you personally set up. Only claim what you did.

## 3. AWS, the minimum

| Service | One-line meaning |
|---|---|
| **IAM** | Who can do what. Users, **roles**, and policies. Rule: **least privilege**. |
| **EC2** | A virtual server you manage. |
| **S3** | Object storage (files, static websites, backups). |
| **RDS** | Managed database (Postgres). AWS handles patches and backups. |
| **Lambda** | Run a function on demand, pay per run, no server to manage. |
| **VPC / security groups** | Your private network and its firewall rules. |
| **CloudWatch** | Logs and metrics. |

A typical setup for the blood bank app: React build in **S3** (served via CloudFront CDN) → Express API on **EC2** → Postgres on **RDS** in a **private subnet** that only the API can reach.

- **EC2 vs Lambda:** EC2 is always-on and fully controllable (long-running servers). Lambda is event-driven and scales to zero (short, bursty jobs), with a time limit and cold starts.
- **Least privilege:** give each service only the permissions it needs, so a leaked credential can do little damage. Never use the root account for daily work. Never commit keys.

## Interview traps

- Calling blocking code inside `async def`: it freezes every other request.
- "CI/CD" isn't a tool. It's a practice; GitHub Actions, GitLab CI and Jenkins implement it.
- Don't say you "know AWS" without naming the services you used and what for.

## Check yourself

<details><summary>What does Pydantic do in FastAPI?</summary>

Validates and parses request data against typed models, returning a 422 with details if it doesn't match, and serializes responses.
</details>

<details><summary>Why can a blocking call inside <code>async def</code> hurt?</summary>

The event loop runs one thing at a time. A blocking call stops it, so no other request is served until it finishes.
</details>

<details><summary>CI vs CD?</summary>

CI automatically builds and tests every change. CD automatically delivers (or deploys) passing changes.
</details>

<details><summary>EC2 vs Lambda?</summary>

EC2 is a server you manage that runs continuously. Lambda runs short functions on demand and scales automatically, with time limits.
</details>

<details><summary>What is least privilege?</summary>

Granting only the minimum permissions needed, so a compromised credential has a small blast radius.
</details>

## Build today (hand-written, AI off)

1. Build the FastAPI donations API above, adding one `Depends` auth check. Exercise it in `/docs`.
2. Put it in a repo with a tiny test (`pytest` + `TestClient`) and a GitHub Actions workflow that runs the test on every pull request. Break the test on purpose and watch the PR fail.
