> **Why this day exists:** everything you learned is only worth something if you can **defend it out loud**. Today is practice, not new material.

## 1. How to defend any bullet

Use four questions for every line of every resume:

1. **What:** one sentence: what did you build or do?
2. **Why:** why this approach over the alternatives?
3. **How:** how does it work, one level deeper than feels comfortable?
4. **Change:** what would you do differently, and how did you know it worked?

Answer shape: **claim → mechanism → evidence → limitation.** Example for the queue bullet (replace with your truth):

> "I cut reply time from about 20 s to 7 s. Most of the delay was fetching five data sources one after another, so the job ran them concurrently on workers, and replies are streamed back. I measured about 20 requests before and after on the same laptop, looking at median and the slowest runs. The limit: the slowest source still sets the floor, and I haven't tested heavy concurrent load."

## 2. Defending a number

For every figure on the resume, be able to answer:

- **Baseline:** what was it before?
- **Measurement:** how, how many times, on what?
- **Cause:** what specifically produced the change?
- **Caveats:** what could make this misleading?

| Number | What you must be able to say |
|---|---|
| **20 s → 7 s** | Which change caused it (parallel? streaming? queue?), how you measured it |
| **2 days → 4 hours** | What was timed (report → fix deployed?), what changed in the process |
| **10,000+ records** | Source, features, split, metric, baseline |
| **7 days ahead** | Forecast horizon, validation method, error vs naive baseline |
| **12,000+ users** | Unique visitors or sessions, period, analytics tool |
| **30+ peers / 15+ beta users** | Who, how feedback was collected, what you changed |
| **5-person team, 3 hospitals, 12+ coordinators, 20+ staff, 7-member panel, 5 data sources, 3 data types** | Names/roles, dates, your exact part |

**Rule:** if you can't back a number up, **soften it** ("roughly", "about", or remove it) **before** an interviewer asks. A caught exaggeration costs more than a modest honest number.

## 3. Likely questions, bullet by bullet

**Community Dreams / Mello FM**
- How does one staff post show up on both the website and app? (Day 3, 6)
- How do you keep the staff-only write access secure? (RLS)
- What makes a React component reusable? Show me one you wrote.
- How did you work in a shared codebase: branching, reviews, merge conflicts?

**PrimaThink: AI Full Stack Engineer**
- Walk me through the blood bank architecture. What would break at 10× scale? (Day 8)
- How does the model predict shortages? Features, metric, baseline? (Day 9)
- How did CI/CD reduce fix time? (Day 7)
- How did you gather requirements from 12 coordinators? How did you train 20 staff? (Day 16)

**PrimaThink: Web Development Intern**
- Why PHP? How is a request handled in PHP? How did you make the site responsive?
- How did you reach 12,000 users, and how did you count them?

**Multimodal AI Agent Runtime**
- Explain RAG and which of your sources used it. What's MCP and how did you use it? (Day 12–13)
- Is it an agent or a workflow? (Day 14)
- Why 20 s, and what exactly made it 7 s? (Day 8)
- How do you stop hallucinations? What if a data source is down?

**Clippy**
- How do you detect secrets? What are the false-negative risks? (Day 13)
- How does on-device semantic search work? (Day 12, 15)

**Apara**
- What does your graphics layer translate? What did you write vs use AI for? (Day 15)

**Harmony**
- Why LSTM and BERT? How did you combine three data types? How did you evaluate? (Day 10–11)

## 4. The mock interview (45 minutes)

Have someone (or Claude) run this order, and answer **out loud with no notes**:

| Minutes | Part |
|---|---|
| 0–5 | "Tell me about yourself" (60–90 s) + "Why this role?" |
| 5–20 | Resume deep-dive: 3 bullets chosen at random, with the four questions |
| 20–35 | One coding problem (talk while you code) |
| 35–42 | One system design or SQL question |
| 42–45 | Your questions for them |

"Tell me about yourself" formula: **present** (MS in Robotics and AI at ASU, building AI and full-stack products) → **past** (what you built at PrimaThink and Mello FM) → **future** (why this company's role).

**Questions to ask them:** what does success look like in the first 90 days? How are engineers and customers/teammates collaborating? What's the hardest problem the team is working on?

## 5. Coding interview habits

1. **Repeat the problem** and ask clarifying questions (input size? duplicates? empty input?).
2. Work through **a small example** by hand.
3. State a **brute-force solution** and its complexity.
4. **Improve** it and say what pattern you're using (see the DSA reference page).
5. **Code it** cleanly, narrating.
6. **Test** with the example, an empty input, and one edge case.
7. State **time and space complexity**.

If stuck: say what you've tried, ask for a hint. Silence is worse than thinking out loud.

## 6. Last-day checklist

- [ ] I can explain every bullet on the resume I'm sending.
- [ ] I have a backed-up answer for every number.
- [ ] I wrote six STAR stories and said them aloud.
- [ ] I can draw the blood bank and voice assistant architectures from memory.
- [ ] I can write a SQL window function query and an `asyncio.gather` example without help.
- [ ] I know exactly what Claude Code did and what I did on Apara.
- [ ] I did one timed mock interview.

## Check yourself (the final questions)

<details><summary>Explain your voice assistant in 60 seconds to a non-technical person.</summary>

Practise yours. Pattern: the problem it solves → what you can say to it → how it finds the answer (looks things up in live sources instead of guessing) → one honest limitation.
</details>

<details><summary>What is the weakest part of your own resume, and how will you handle it if asked?</summary>

Pick it now (likely a number, or the Apara contribution split) and prepare an honest answer.
</details>

<details><summary>What would you build next on any one of your projects?</summary>

Have one concrete improvement ready for each project, with the reason.
</details>
