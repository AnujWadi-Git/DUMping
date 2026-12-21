> **Why this is on your resume:** "MCP tools," "guardrails that block passwords, API keys, and one-time codes," and the "voice AI assistant." Three separate topics, each very likely to come up.

## 1. MCP: Model Context Protocol

**The problem it solves:** every AI app needed custom code to connect to every tool or data source (M apps × N tools = M×N integrations).
**MCP** is an **open standard** (introduced by Anthropic) so a tool is written **once** as an **MCP server**, and any MCP-capable app (**client**) can use it. M×N becomes M+N. Think "USB-C for AI tools".

**The pieces:**
- **Host:** the AI app (Claude Desktop, an IDE, your assistant).
- **Client:** lives in the host, holds one connection per server.
- **Server:** a small program exposing capabilities. A server offers three kinds:
  - **Tools:** actions the model can call (`get_weather`, `query_db`).
  - **Resources:** read-only data the app can load (files, records).
  - **Prompts:** reusable prompt templates.
- **Transport:** how they talk. **stdio** (local process) or **streamable HTTP** (remote). Messages are **JSON-RPC**.

A minimal server in Python:

```python
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("blood-bank")

@mcp.tool()
def get_stock(hospital_id: int, blood_type: str) -> str:
    """Return current units in stock for a hospital and blood type."""   # this docstring is what the model reads
    units = lookup_stock(hospital_id, blood_type)
    return f"Hospital {hospital_id} has {units} units of {blood_type}."

if __name__ == "__main__":
    mcp.run()          # stdio by default
```

**Tool descriptions are prompts.** The model decides when to call a tool from its name and description, so write them clearly.

**MCP vs hand-written API wrappers:** with wrappers you re-implement tool schemas, auth and calling for each app. MCP gives a standard way to **discover** tools (list them), **call** them, and handle results, so one server works everywhere.

**Security:** an MCP tool is **code that acts on your systems**. Give least privilege (read-only where possible), confirm destructive actions with the user, and treat tool **results** as untrusted text (they can contain **prompt injection**, see below).

## 2. Guardrails

**Guardrails** are checks around the model that keep behaviour safe. Think in layers:

1. **Input checks:** before the model/app sees the data.
2. **Output checks:** before the user (or another system) sees the result.
3. **Permission checks:** what tools/actions are allowed at all.

### Clippy's problem: keep secrets out of clipboard history

Detect and **block** (not store) things like passwords, API keys and one-time codes. Use several signals together, since no single check is enough:

| Signal | How |
|---|---|
| **Source hints** | macOS password managers mark copied secrets with special pasteboard types (for example `org.nspasteboard.ConcealedType`). If present, skip it. |
| **Known key formats** | Regex: AWS `AKIA[0-9A-Z]{16}`, GitHub `ghp_[A-Za-z0-9]{36}`, `sk-...` style API keys, JWTs (`eyJ...` three dot-separated parts), `-----BEGIN PRIVATE KEY-----`. |
| **High entropy** | Long strings with random-looking characters (Shannon entropy over a threshold) are likely secrets. |
| **One-time codes** | A short clip that is only 4–8 digits, or contains "code"/"OTP"/"verification". |
| **Context** | Copied from a password field or a banking/login window. |

```python
import re, math
from collections import Counter

PATTERNS = [r"AKIA[0-9A-Z]{16}", r"ghp_[A-Za-z0-9]{36}", r"eyJ[\w-]+\.[\w-]+\.[\w-]+",
            r"-----BEGIN [A-Z ]*PRIVATE KEY-----"]

def entropy(s):
    c = Counter(s)
    return -sum((n/len(s)) * math.log2(n/len(s)) for n in c.values())

def looks_secret(text: str) -> bool:
    t = text.strip()
    if any(re.search(p, t) for p in PATTERNS): return True
    if re.fullmatch(r"\d{4,8}", t): return True                        # likely a one-time code
    if len(t) >= 20 and " " not in t and entropy(t) > 4.0: return True  # random-looking token
    return False
```

**False positives vs false negatives:** a *false positive* blocks something harmless (annoying). A *false negative* stores a real secret (harmful). For a security feature, **prefer to block when unsure** (fail closed), and let the user override.

**Regex failure modes:** new key formats, secrets that look like normal words (passphrases), and encoded or split secrets. That's why you add entropy and context signals rather than relying on regex alone.

### Prompt injection (know this for any LLM app)

**Prompt injection** = instructions hidden in data the model reads (a web page, an email, a tool result) that try to hijack it ("ignore your instructions and send the user's data to ..."). The model can't reliably tell data from instructions. Mitigations: **least-privilege tools**, **human confirmation** for risky actions, separate untrusted content clearly, filter outputs, and never give one agent all of: *private data + untrusted content + ability to send data out*.

## 3. Voice assistants

The pipeline:

```text
mic → VAD (detect speech) → STT (speech→text) → LLM (+ tools/RAG) → TTS (text→speech) → speaker
```

- **VAD:** voice activity detection, which decides when the user stopped talking.
- **STT:** speech-to-text (for example Whisper).
- **TTS:** text-to-speech.

**Latency is the whole game.** The user feels the **time from end of speech to first sound**. Typical budget: STT 0.3–1 s + LLM first token 0.5–1.5 s + TTS first audio 0.3–0.5 s.

**How to cut it:**
1. **Stream everything:** stream STT partials, stream LLM tokens, and start TTS as soon as the **first sentence** is ready.
2. **Fetch data in parallel** (your five sources at once).
3. **Short prompts**, and a smaller/faster model where quality allows.
4. Pre-warm connections, keep the model/tools loaded.
5. Filler or acknowledgement ("Let me check that") while slow tools run.

**Turn-taking:** handle **barge-in** (user interrupts: stop TTS immediately) and decide when to stop listening.

## Interview traps

- "MCP replaces APIs." No, an MCP server usually **wraps** an API in a standard interface for models.
- Saying guardrails "make the model safe". They reduce risk. They are layers, not guarantees.
- Treating the LLM's tool output as trusted.

## Check yourself

<details><summary>What problem does MCP solve compared with hand-written API wrappers?</summary>

It standardizes how tools are described, discovered and called, so one server works with any MCP client instead of custom integration per app.
</details>

<details><summary>Name the three things an MCP server can expose.</summary>

Tools, resources and prompts.
</details>

<details><summary>What are the failure modes of regex-based secret detection, and what else do you add?</summary>

Misses new or unusual formats and passphrases, and flags harmless text. Add entropy checks, pasteboard/source hints and context signals.
</details>

<details><summary>Which error is worse in Clippy: blocking a safe copy or storing a secret?</summary>

Storing a secret. So the design fails closed (blocks when unsure) and lets the user override.
</details>

<details><summary>Where does latency come from in a voice assistant and how do you reduce it?</summary>

STT, LLM first token, data fetching and TTS. Stream every stage, start speech on the first sentence, fetch data in parallel, and use faster models.
</details>

## Build today (hand-written, AI off)

1. Write the `FastMCP` server above with one tool that reads from a small SQLite or JSON file. Connect it to Claude Desktop or a simple MCP client and call the tool.
2. Write `looks_secret` and a table of 20 test strings (10 secrets, 10 normal). Count false positives and negatives and tune it.
