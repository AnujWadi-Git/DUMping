# 15-Day Crash Plan: defend every bullet on your resumes

Goal: in 15 days you will not master everything. You will be able to **explain, draw and defend** every line on your resumes. Depth goes where interviewers probe hardest: your own projects and the numbers.

Full details for each topic (resources, builds, questions) are in `resume-learning-path.md`. Step numbers below point to it.

## Ground rules (no vibe coding)

1. **AI off while you build.** Turn off Copilot, Cursor, Claude Code and chat assistants. You type every line.
2. **Stuck? Docs first.** Official docs, your notes, a debugger. Write down what you tried.
3. **Claude reviews afterward.** Paste your finished code and ask for bugs and edge cases. Ask it to point, not rewrite, and fix issues yourself.
4. **Then the no-notes check.** Answer the day's questions out loud, then ask Claude to quiz you and grade your answers.

## Daily rhythm (about 6.5 hrs)

| Block | Time | What |
|---|---|---|
| Learn | 2 hrs | Read or watch only the listed resource |
| Build by hand | 2.5 hrs | The mini-build, AI off |
| DSA by hand | 1 hr | 2 problems (NeetCode 150). Try 30 min before reading an editorial, then re-code from memory |
| Claude reviews | 20 min | Review of your finished code, no rewriting |
| No-notes check | 25 min | Answer the questions out loud, then get quizzed |
| Flashcards | 15 min | Write 5 cards, including every question you missed |

If a day runs long, cut the Learn block, not the Build or the no-notes check.

## What to cut (skim only, 30 min each)

PHP, Computer Vision, Reinforcement Learning, Spark/data processing at scale, deep AWS, detailed D3D12 internals. Learn a 2-minute honest answer for each one so you aren't caught blank, and expect shallow questions on them.

---

## Added later: two extra days (the interactive page is now 17 days)

- **SQL from scratch**, placed before the Postgres day. SELECT and NULLs, aggregates, joins, CTEs, window functions. Build 15 queries by hand on a local Postgres with AI off. Go deeper with 2 problems a day on pgexercises.com.
- **What agentic AI really is**, placed after MCP. Workflow vs agent, the agent loop, memory and planning, the five common patterns, why agents fail, how to make them reliable, and when not to use one. Build a minimal agent from scratch with 3 tools and a step limit, then rebuild it as a fixed workflow and compare.

The page at the artifact link has the full day-by-day detail for both.

## Days 1-6: the full-stack story (3 of your 4 jobs live here)

**Day 1: Git, the web and HTTP.** Path steps 0.1, 1.3.
Build: a repo with a branch, a PR and a resolved conflict. Trace one HTTP request end to end.
Explain: merge vs rebase; what happens when you type a URL.

**Day 2: JavaScript and TypeScript.** Steps 1.2, 2.1.
Build: a page that fetches an API and renders a list with loading/error states, converted to TypeScript.
Explain: the event loop, closures, `unknown` vs `any`, why TS helps a team.

**Day 3: React and Capacitor.** Steps 2.2, 2.3 (also skim the 1.1 responsive-CSS part).
Build: an events browser with search and a reusable `EventCard`, wrapped in Capacitor and run in a simulator.
Explain: what triggers a re-render; what makes a component reusable; Capacitor vs React Native.

**Day 4: Node, Express and REST.** Step 3.1.
Build: a CRUD API for donation records with validation and auth.
Explain: middleware, what makes an API RESTful, PUT vs PATCH, sessions vs JWT.

**Day 5: PostgreSQL and Supabase.** Steps 3.2, 3.3.
Build: the blood-bank schema (donors, donations, hospitals, inventory) with joins, an index checked via `EXPLAIN`, and a Supabase `events` table with RLS that your React app reads.
Explain: what an index costs; ACID; how one table feeds both web and app; what RLS protects.

**Day 6: FastAPI, CI/CD and AWS basics.** Steps 3.4, 4.1, plus skim 4.2.
Build: a GitHub Actions workflow (test on PR, deploy on merge); one FastAPI endpoint with a Pydantic model.
Explain: why CI/CD took bug fixes from two days to four hours; EC2 vs Lambda; least-privilege IAM.

---

## Days 7-10: ML story (blood bank model and Harmony)

**Day 7: System design and the job queue.** Steps 4.3, 7.7.
Build: draw the blood-bank system at 3 hospitals and then 300. Build a FastAPI endpoint that calls 5 slow sources in parallel and measure before and after.
Explain: what breaks first as traffic grows. **Exactly what made 20s become 7s** (parallelism, offloading, or not blocking); a queue alone doesn't make anything faster.

**Day 8: Classical ML and forecasting.** Steps 5.1, 5.2, 5.3.
Build: a 7-day-ahead forecast on synthetic donation data, compared against a naive baseline using walk-forward validation.
Explain: overfitting; why accuracy is a bad metric for rare shortages; why you can't shuffle time series; how you know the model beats a baseline.

**Day 9: Deep learning and LSTM.** Steps 6.1, 6.2.
Build: a small network in PyTorch, then an LSTM sequence classifier.
Explain: what backprop computes; what problem LSTM gates solve.

**Day 10: Transformers, BERT and fusion.** Steps 6.3, 6.4, skim 6.5.
Build: fine-tune BERT on a small text-classification set with Hugging Face.
Explain: why attention beat RNNs; why fine-tune; **what the three data types in Harmony are and how you combined them.** (Write that answer down from your own project today.)

---

## Days 11-13: the LLM and native story (your strongest differentiators)

**Day 11: LLM APIs, embeddings and RAG.** Steps 7.1, 7.2, 7.3.
Build: a Q&A bot over 3 sources with embeddings, retrieval and cited answers.
Explain: context window; how tool calling works step by step; why chunk; how RAG reduces hallucination; what you do when retrieval is wrong.

**Day 12: MCP, guardrails and voice.** Steps 7.4, 7.5, 7.6.
Build: a small MCP server exposing one data source, called from Claude; a filter that detects API keys and OTP-like strings.
Explain: what MCP solves vs hand-written wrappers; regex failure modes; which error is worse (blocking a safe copy or storing a secret); where voice latency comes from.

**Day 13: Swift, on-device LLMs, Metal and Apple Silicon.** Steps 8.1, 8.2, 8.3, 8.4. This is the hardest day; stay at overview depth.
Build: a menu bar app that logs clipboard text and expires it after 24 hours. Read one DXVK-style explanation of how a D3D call maps to another API.
Explain: how you watch the clipboard on macOS; why on-device for a clipboard; what the D3D12-to-Metal layer translates and where performance is lost. Be honest about what Claude Code did versus what you did.

---

## Days 14-15: turn knowledge into interview performance

**Day 14: AI agents, leadership stories and the FDE angle.** Steps 9.1, 9.2, 9.3.
Build: one STAR story (Situation, Task, Action, Result with numbers) per bullet that mentions people: leading 5, interviewing 12+ coordinators, training 20+ staff, the 7-member panel, 30+ peers, 15+ beta users. Write a 10-minute demo script of the voice assistant for a non-technical customer.
Explain: how you ensure agent-written code is correct; how an FDE differs from a standard SWE.

**Day 15: full mock drill.**
- Morning: for **every bullet on every resume**, answer What / Why this approach / How it works one layer deeper / What you'd change and how you measured it. Cross out or soften any number you can't back up.
- Afternoon: a 45-minute mock interview. Ask Claude (or a friend) to grill you bullet by bullet, then a system-design question, then 2 DSA problems.
- Last hour: review flashcards.

---

## Which resume needs which days

- **Software Engineer resume:** Days 1-7, 13 and DSA daily
- **FDE/Solutions resume:** Days 4-7, 11-12, 14
- **AI Engineer resume:** Days 8-13

If you're applying to only one role type, spend extra time on its days and reduce the others to flashcard review.

## Honest limits

- 15 days gets you to "credible and can defend my own work", not to production mastery of PyTorch, graphics APIs or AWS.
- Build every mini-project, even tiny ones. Real code you wrote this week is what makes your answers sound lived-in.
- The most dangerous bullets are the ones with numbers (20s to 7s, 2 days to 4 hours, 10,000+ records, 12,000+ users) and the Apara graphics-layer claim. Spend your Day 15 time there.
