> **Why this is on your resume:** "Multimodal AI Agent Runtime," "MCP tools," and "using AI coding agents." The word *agent* is badly overused. If you can say precisely what it means, you stand out.

## 1. The honest definition

Two things people mix up (this is the distinction Anthropic uses in its guidance on building agents):

- **Workflow:** the **code** decides the steps. An LLM is one component inside a path *you* wrote. Predictable.
- **Agent:** the **model** decides the steps. It runs in a **loop**, choosing which tool to use next based on what it just learned, until it decides it is done. Flexible, less predictable.

A spectrum, simplest to most autonomous:

| Level | What it is | Example |
|---|---|---|
| 1. Single call | One prompt → one answer | "Summarize this email" |
| 2. Augmented call | One call + retrieval or one tool | RAG answer with citations |
| 3. **Workflow** | Fixed multi-step pipeline of calls | Fetch 5 sources → summarize each → combine |
| 4. **Agent** | Model loops, picks tools, adapts | Coding agent that reads files, edits, runs tests, fixes errors |

**Rule of thumb:** use the **simplest** level that solves the problem. Add autonomy only when the steps genuinely can't be known in advance.

## 2. The agent loop

```text
          ┌────────────────────────────────────────────┐
          ▼                                            │
 goal → [ model: decide ] → tool call? ──yes──▶ run tool → add result to context
                              │
                              no
                              ▼
                        final answer
```

Everything else (frameworks, "multi-agent" systems) is built on this loop. Here is the whole thing in about 30 lines:

```python
import anthropic
client = anthropic.Anthropic()

TOOLS = [
  {"name": "search_notes", "description": "Search the user's notes for a keyword.",
   "input_schema": {"type": "object", "properties": {"query": {"type": "string"}}, "required": ["query"]}},
  {"name": "calculator", "description": "Evaluate a simple arithmetic expression.",
   "input_schema": {"type": "object", "properties": {"expr": {"type": "string"}}, "required": ["expr"]}},
]
IMPL = {"search_notes": lambda query: search(query), "calculator": lambda expr: str(safe_eval(expr))}

def run_agent(goal: str, max_steps: int = 8):
    messages = [{"role": "user", "content": goal}]
    for step in range(max_steps):                                   # STEP LIMIT: never loop forever
        resp = client.messages.create(model="claude-sonnet-5-5", max_tokens=1024,
                                      tools=TOOLS, messages=messages)
        print(f"step {step}: stop_reason={resp.stop_reason}")         # LOG EVERY STEP
        if resp.stop_reason != "tool_use":
            return resp.content[0].text                              # model chose to finish
        messages.append({"role": "assistant", "content": resp.content})
        results = []
        for block in resp.content:
            if block.type == "tool_use":
                try:
                    out = IMPL[block.name](**block.input)
                except Exception as e:
                    out = f"Error: {e}"                              # let the model see and recover from errors
                results.append({"type": "tool_result", "tool_use_id": block.id, "content": str(out)})
        messages.append({"role": "user", "content": results})
    return "Stopped: step limit reached."
```

The four ingredients of any agent: **a model, tools, a loop, and a stop condition.**

## 3. The parts of an agent

- **Tools:** how it acts and gets information. Few, well-named, narrow tools with clear descriptions beat many vague ones. Tool design is half the work.
- **Memory:**
  - *Short-term:* the conversation/context so far (limited by the context window).
  - *Long-term:* stored notes, vector search, or a database it can read/write.
  - *Compaction:* summarize old steps when the context fills up.
- **Planning:** the model reasons about next steps. Some agents write an explicit plan first, then follow and revise it.
- **Environment / feedback:** the real world pushes back (tests fail, API errors). The agent improves because of that **ground truth** feedback. Agents without it just drift.

## 4. Workflow patterns (often better than a full agent)

1. **Prompt chaining:** step A → step B → step C, with a check between steps.
2. **Routing:** classify the request, send it to a specialized path.
3. **Parallelization:** run independent sub-tasks at once (like your five data sources), then combine.
4. **Orchestrator-workers:** a lead model splits a task and hands pieces to worker calls.
5. **Evaluator-optimizer:** one call produces, another critiques, repeat until good.

## 5. Why agents fail, and what to do

| Failure | Mitigation |
|---|---|
| **Compounding errors** (each step 90% right → 10 steps ≈ 35%) | Fewer steps, verify between steps, use workflows where possible |
| **Wrong tool or bad arguments** | Clear tool descriptions, narrow tools, validate inputs |
| **Infinite or wasteful loops** | Step limit, budget limit, loop detection |
| **Context bloat** (history grows, quality drops) | Compaction, return short tool results |
| **Prompt injection** from tool results or web pages | Least privilege, human approval for risky actions, treat results as untrusted |
| **Irreversible actions** (delete, send, pay) | Human-in-the-loop confirmation, dry runs, read-only by default |
| **Cost and latency** (many model calls) | Smaller models for easy steps, caching, parallel calls |
| **No way to know if it's working** | **Evals:** a test set of tasks with expected outcomes, run after every change; log every step |

**The risky combination:** an agent that has (1) access to private data, (2) reads untrusted content, and (3) can send data out. An attacker can make it leak. Remove at least one of the three.

## 6. When not to use an agent

Use a **single call or fixed workflow** when the steps are known, when it must be fast and cheap, or when errors are costly and you can't verify. Reach for an agent when the path **really can't be predicted** (open-ended coding, research, troubleshooting) *and* you can check the results.

**"Multi-agent" systems** (several agents talking) add cost and complexity. Try one agent with good tools first.

## 7. Your own projects, in this vocabulary

- **Coding agents (Claude Code and similar)** are agents: a loop with tools like read file, edit file, run command, run tests, using test output as feedback.
- **Your voice assistant:** decide honestly. If the model picks **which** of the five sources to call (and might call several in sequence), that's agentic (level 4). If your code always fetches all five and then the model summarizes, that's a **workflow with parallelization** (level 3). Both are respectable. Calling a workflow "an agent" and being unable to explain the difference is what hurts.

## Interview traps

- "An agent is just an LLM with tools." Closer: **a model that chooses its own next step in a loop** until it decides it's done.
- "Frameworks like LangChain make agents." Frameworks wrap the loop above. Understand the loop first.
- "More autonomy is better." More autonomy = less predictable. It must be earned with evals.

## Check yourself

<details><summary>What is the difference between a workflow and an agent?</summary>

In a workflow, your code fixes the sequence of steps. In an agent, the model decides the next step each time, inside a loop, and decides when to stop.
</details>

<details><summary>Walk through one turn of an agent loop.</summary>

Send the goal and tools to the model. If it requests a tool, run it, append the result to the conversation, and call the model again. Repeat until the model gives a final answer or a step limit is hit.
</details>

<details><summary>Name three ways agents fail and one fix for each.</summary>

Compounding errors (fewer steps, verification), infinite loops (step limit), prompt injection (least privilege plus human approval), context bloat (compaction), wrong tool choice (clearer tool descriptions).
</details>

<details><summary>When would you refuse to use an agent?</summary>

When a single call or fixed workflow is enough, when speed, cost or predictability matter most, or when mistakes are irreversible and can't be verified.
</details>

<details><summary>What's in your voice assistant that is agentic, and what is just a pipeline?</summary>

Answer from your own design: tool selection by the model is agentic. Fixed fetch-then-answer steps are a workflow.
</details>

## Build today (hand-written, AI off)

Write the agent loop above **from scratch with no framework**. Give it 3 tools you implement yourself (search a folder of notes, read a file, a safe calculator). Add a step limit and print every step. Give it a task needing 2–3 tool calls, such as "Find the note about hospital 3 and compute how many days of O- stock remain at 4 units/day." Then rebuild the same task as a fixed 3-step workflow and compare steps, cost (tokens) and reliability over 5 runs.
