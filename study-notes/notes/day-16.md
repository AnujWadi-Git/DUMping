> **Why this is on your resume:** "using AI coding agents," "Led a five-person team," "interviewing 12+ coordinators," "training 20+ non-technical staff," "presented to a seven-member faculty panel," and the FDE and Solutions version overall. Behavioural questions are scored on **specific stories**, so today you write them.

## 1. Working with AI coding agents (say this well)

Hiring managers now ask about this directly. The strong answer is: **"I direct the tool and I verify its output. I'm accountable for what ships."**

Good habits:
- **Give context:** a project notes file (like `CLAUDE.md`) with the stack, conventions and how to run tests.
- **Small, specific tasks** with a clear definition of done. Ask for a **plan first** on anything non-trivial.
- **Read every diff.** If you can't explain a change, don't merge it.
- **Tests are the guardrail:** run them; write the tricky ones yourself.
- **Know the failure modes:** invented APIs/functions, over-engineered solutions, "fixing" a test instead of the bug, quietly changing unrelated code, and security slips (hard-coded keys, missing validation).
- **Review like a teammate's PR.** For shared codebases (Mello FM), follow the team's review process like any other contributor.

A strong sample answer: *"On Mello FM I used agents to draft features in a shared repo. I'd write a clear ticket-style prompt, review the diff, run the tests, and fix what was wrong before opening a PR. The agent speeds up typing, but I own the design and correctness."* (Only say what's true for you.)

This course is about being able to code **without** the agent, which is exactly what interviewers test in live coding. Use the agent as a multiplier, not a crutch.

## 2. Telling a story: the STAR method

For any "tell me about a time…" question:

- **S**ituation: one or two sentences of context.
- **T**ask: what you were responsible for.
- **A**ction: what **you** did (use "I", be specific; this is the longest part).
- **R**esult: the outcome, with a number if you honestly have one, and what you learned.

Aim for **90 seconds** out loud. Template (fill with **your real details**, never invented ones):

```text
S: At PrimaThink, three hospitals needed to track blood stock, and they used ____.
T: I led a team of five to build ____, and I owned ____.
A: I interviewed ___ coordinators to learn ____. I decided ____ because ____.
   When ____ went wrong, I ____. I trained ___ staff by ____.
R: ____ (measurable result). Looking back, I'd ____.
```

Write **one story per bullet** that involves people:

| Resume bullet | Questions it answers |
|---|---|
| Led a five-person team | Leadership, conflict, delegation, deadlines |
| Interviewed 12+ coordinators | Requirements gathering, listening, prioritizing |
| Trained 20+ non-technical staff | Communication, teaching, empathy |
| Presented to a seven-member faculty panel | Presenting under pressure, handling hard questions |
| Demoed to 30+ peers, then fixed slowness | Acting on feedback |
| Co-founded Apara, 15+ beta users | Initiative, ownership, learning from users |

## 3. Leading a small team

What to be ready to explain:
- **How you split work** (by feature or by layer) and why.
- **How you kept everyone aligned:** short regular check-ins, a shared board, clear owners for each task.
- **Code review and Git rules** the team followed.
- **How you handled someone falling behind or a disagreement:** talk early, find the blocker, adjust scope.
- **A decision you made with incomplete information** and how it turned out.

## 4. Requirements interviews (talking to users)

Principles that work (from *The Mom Test*, a short book worth reading):
- Ask about **their real life and past behaviour**, not "would you use this?" People are polite and will say yes.
- Ask **"Walk me through the last time you..."** and **"What was the hardest part?"**
- **Watch the actual workflow** (paper forms, phone calls) because what people do differs from what they say.
- **Dig into emotion and cost:** "What happens when that goes wrong?"
- **Summarize back** what you heard to confirm, then **prioritize**: must-have vs nice-to-have.
- Listen for **workarounds** (spreadsheets, sticky notes). They show real pain.

**Prepare one concrete finding:** "A coordinator told me X, so we built Y instead of Z." That is the single best proof of the skill.

## 5. Training non-technical users

- Start from **their tasks** ("record a donation"), not from features.
- **Short written guide with screenshots**, plus a **live walkthrough**.
- Let them **practise on a safe test copy** with realistic scenarios.
- **Collect questions**, fix confusing screens, and re-train on changes.
- Measure: did they complete the task unaided? Fewer support questions over time?

## 6. Forward Deployed Engineering (for the FDE and Solutions resume)

**What an FDE is:** an engineer embedded with customers who **builds and deploys software in the customer's real environment**. Closer to the customer than a typical software engineer, more hands-on-code than a pre-sales solutions engineer.

Skills interviewers look for:
- **Understand messy real problems** and scope them with non-technical people.
- **Integrate with imperfect existing systems** (old databases, odd APIs, spreadsheets).
- **Prototype fast, ship, iterate** with the customer.
- **Communicate clearly** at every level, and write simple docs.
- **Own the outcome** end to end, including when something breaks at the customer site.
- Solid coding, APIs, SQL, and increasingly LLM/agent skills.

Typical interview shapes: a **customer scenario** ("a hospital wants X, how do you start?"), an **integration/debugging** case, **coding**, and **behavioural** questions about customers.

**A good answer to "how do you start?":** clarify the real goal and who uses it → map the current workflow and data → find the smallest useful thing to ship → build a quick prototype → get feedback → harden → train users and monitor.

Your best evidence: the blood bank project (**real users, real stakeholders, deployed**) and the voice assistant (fast prototype, user feedback, improved latency).

## 7. Presenting to a panel

- **Structure:** problem → approach → results → limits → next steps. Lead with the result.
- Answering hard questions: **pause, restate the question, answer directly, give evidence, and say "I don't know, here's how I'd find out"** when true.
- Never bluff. Panels spot it immediately and it costs trust.
- Know your model's weakest point (small data, label noise) and **say it before they do**.

## Interview traps

- Using "we" for everything. Interviewers want to know what **you** did.
- Stories with no result or no number.
- Claiming AI-written work as your own understanding.
- Vague leadership claims ("I led the team") with no example of a decision.

## Check yourself

<details><summary>What does STAR stand for, and which part should be longest?</summary>

Situation, Task, Action, Result. The Action (what you did) should take the most time.
</details>

<details><summary>How do you make sure agent-written code is correct and maintainable?</summary>

Give clear context, ask for small changes, read every diff, run and write tests, and only merge what I can explain.
</details>

<details><summary>What did the coordinators tell you that changed what you built?</summary>

Answer with one real finding from your project. Prepare it now.
</details>

<details><summary>How is a forward deployed engineer different from a typical software engineer?</summary>

An FDE works embedded with customers, builds and deploys in their environment, and owns solving their specific problem, rather than building one product for many users.
</details>

## Build today (hand-written, AI off)

Write, by hand, **six STAR stories** (one for each row in the table above) in 5–6 lines each, with real details and honest numbers. Then write a 10-minute demo script for your voice assistant aimed at a **non-technical** customer: the problem, a live example, what it can't do yet, and how you'd deploy it. Say each story aloud once and time it.
