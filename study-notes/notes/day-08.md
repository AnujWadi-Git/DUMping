> **Why this is on your resume:** "System Design" coursework, and "cut reply wait from 20 to 7 seconds with a job queue." The second one will be probed hard, so understand exactly *why* it got faster.

## 1. How to answer any system design question

Follow the same six steps every time:

1. **Clarify requirements:** what must it do? How many users? Read-heavy or write-heavy? What matters most (speed, accuracy, uptime)?
2. **Estimate scale:** requests per second, data size.
3. **Define the API and data model.**
4. **Draw the simple version first:** client → server → database.
5. **Find the bottleneck** and add one building block to fix it.
6. **Discuss trade-offs** and failure cases.

Quick numbers: 1 million requests/day ≈ 12 requests/second. A single decent server handles hundreds to thousands of simple requests/second. Most startups never need more than a well-tuned single database.

## 2. The building blocks

- **Load balancer:** spreads requests across several identical servers. Makes servers replaceable and gives redundancy. Servers should be **stateless** (no user data in server memory) so any one can handle any request.
- **Cache (Redis):** keep hot data in memory. *Cache-aside*: check cache → on a miss read the database → store in cache with a **TTL**. Hard part: **invalidation** (stale data).
- **Database replicas:** copy the database; send **reads** to replicas, **writes** to the primary. Replicas lag slightly (eventual consistency).
- **Sharding:** split data across databases by a key (e.g. hospital ID). Scales writes, but adds complexity (cross-shard queries). Do it last.
- **CDN:** serves static files from servers near the user.
- **Message queue:** decouples "accept the work" from "do the work" (next section).
- **Indexes:** the cheapest scaling tool there is (Day 6).

**Consistency vs availability:** when the network splits, a system must choose to stay available (maybe return stale data) or stay consistent (refuse some requests). Banks lean consistent. Social feeds lean available.

## 3. Applied: the blood bank at 3 hospitals, then at 300

**At 3 hospitals:** one API server + one Postgres + backups is enough. Don't over-engineer. Key concerns: correctness of stock counts (transactions), security of patient data, and uptime.

**At 300 hospitals:**
- Run several stateless API servers behind a **load balancer**.
- **Read replicas** for dashboards and reports; **Redis cache** for stock summaries.
- A **queue + workers** for slow jobs like the 7-day shortage forecast, run on a schedule and stored in a table the dashboard reads.
- Keep one Postgres primary for writes; plan **sharding by region/hospital** only if write volume demands it.
- **Multi-tenancy:** every row tied to a hospital, enforced in queries or Row Level Security.
- **Monitoring and alerts**, and **backups with restore tests**.

## 4. Job queues

**The problem:** some work is slow (calling an LLM, generating a report, training a model). If the web request waits for it, users stare at a spinner and servers are tied up.

**The pattern:**

```text
Client ──POST /ask──▶ API ──enqueue job──▶ [ Queue ] ──▶ Worker(s)
   ▲                  │ returns job_id                      │ does slow work
   └──── poll / stream / websocket for the result ◀── result store
```

Parts: **producer** (API), **broker** (Redis, RabbitMQ, SQS), **workers**, **result store**.

Reliability essentials:
- **Retries with exponential backoff** for temporary failures.
- **Idempotency:** running the same job twice must be safe (use a job ID and check "already done?").
- **Dead-letter queue:** jobs that keep failing go aside for inspection.
- **Visibility timeout / acknowledgements:** a job isn't removed until the worker confirms success.

## 5. The honest explanation of "20 s → 7 s"

A queue by itself **does not** make work faster. It moves work off the request and lets you run it on workers, in parallel. The speedup comes from **what you did with that freedom**. Work out which of these applies to your project:

| Cause | Example |
|---|---|
| **Parallel calls** to independent data sources | 5 sources × ~3 s one after another = 15 s. In parallel ≈ the slowest one ≈ 3 s |
| **Not blocking** the request | Return quickly, finish in the background |
| **Streaming** the answer | First words appear in 2 s even if the full answer takes 7 s |
| **Caching** repeated lookups | Skip repeated slow calls |
| **Smaller/faster model** for routing | Cheaper first step |

The parallel version in Python:

```python
import asyncio, httpx

async def fetch(client, url):
    r = await client.get(url, timeout=5)
    return r.json()

async def gather_sources(urls):
    async with httpx.AsyncClient() as client:
        results = await asyncio.gather(*(fetch(client, u) for u in urls),
                                       return_exceptions=True)   # one failure doesn't kill the rest
    return [r for r in results if not isinstance(r, Exception)]
```

Timing sequentially = **sum** of the calls. Timing in parallel = **max** of the calls.

**How to measure:** run the same 20+ questions before and after; record **p50** (median) and **p95** (slowest 5%), not just one try. State the machine and network. If you can't, say "roughly" and give your best-known explanation.

## Interview traps

- "We added a queue so it got faster." Interviewers will ask: *why does a queue reduce latency?* Have the real answer above.
- Adding sharding or Kubernetes to a problem that an index would fix.
- Forgetting failure handling: what if the worker dies halfway?

## Check yourself

<details><summary>Why make servers stateless?</summary>

So any server can handle any request. Then you can add, remove or replace servers freely behind a load balancer.
</details>

<details><summary>What is cache-aside?</summary>

Look in the cache first; on a miss, read from the database and write the result into the cache (with a TTL) for next time.
</details>

<details><summary>Name two things that make a job queue reliable.</summary>

Retries with backoff, idempotent jobs, acknowledgements, and a dead-letter queue.
</details>

<details><summary>How can five 3-second API calls take about 3 seconds total?</summary>

Run them concurrently. Total time becomes the slowest call instead of the sum.
</details>

<details><summary>What is p95 latency and why use it?</summary>

The time under which 95% of requests finish. It shows the slow tail that averages hide.
</details>

## Build today (hand-written, AI off)

1. On paper: draw the blood bank system for 3 hospitals, then for 300. For each box you add, write the problem it fixes.
2. Code: write a FastAPI endpoint that calls 5 fake slow APIs (use `await asyncio.sleep(3)`). Time it sequentially, then with `asyncio.gather`. Print both times. Then add a simple background worker version with a Redis list or Python `queue` to feel the pattern.
