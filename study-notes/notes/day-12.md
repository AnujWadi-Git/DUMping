> **Why this is on your resume:** "Claude LLM APIs, RAG ... grounded answers from five live data sources," and "embeddings for search" in Clippy. This is the core of your AI Engineer story.

## 1. Calling an LLM API

An LLM predicts the next **token** over and over. You send **messages**, it returns text.

```python
import anthropic

client = anthropic.Anthropic()            # reads ANTHROPIC_API_KEY from the environment

resp = client.messages.create(
    model="claude-sonnet-5-5",
    max_tokens=1024,                       # limit on the reply length
    system="You answer questions about blood bank stock. Be brief.",
    messages=[{"role": "user", "content": "Which hospital is lowest on O-negative?"}],
)
print(resp.content[0].text)
```

Concepts to know cold:

- **Tokens:** the unit of text the model reads and writes (roughly ¾ of a word). **You pay per token** (input and output), and latency grows with output length.
- **Context window:** the maximum tokens (your messages + the reply) the model can consider at once. Anything outside it doesn't exist for the model. The API is **stateless**: you resend the whole conversation each time.
- **System prompt:** instructions that set role and rules. **User/assistant messages** form the conversation.
- **Temperature:** randomness. Low (0) = consistent, good for extraction and tools. Higher = more varied.
- **Streaming:** receive tokens as they are generated, so the user sees the first words quickly. Huge for perceived speed.
- **Hallucination:** fluent but false output. The model has no built-in fact-check. It is the reason RAG and tools exist.

### Tool calling (function calling)

You describe tools; the model **asks** you to run one; **your code** runs it and sends back the result.

```python
tools = [{
    "name": "get_stock",
    "description": "Get current units in stock for a hospital and blood type.",
    "input_schema": {
        "type": "object",
        "properties": {"hospital_id": {"type": "integer"}, "blood_type": {"type": "string"}},
        "required": ["hospital_id", "blood_type"],
    },
}]

messages = [{"role": "user", "content": "How much O- does hospital 3 have?"}]
resp = client.messages.create(model="claude-sonnet-5-5", max_tokens=1024, tools=tools, messages=messages)

if resp.stop_reason == "tool_use":                              # model wants a tool
    call = next(b for b in resp.content if b.type == "tool_use")
    result = get_stock(**call.input)                            # YOUR code runs it
    messages.append({"role": "assistant", "content": resp.content})
    messages.append({"role": "user", "content": [
        {"type": "tool_result", "tool_use_id": call.id, "content": str(result)}]})
    final = client.messages.create(model="claude-sonnet-5-5", max_tokens=1024, tools=tools, messages=messages)
    print(final.content[0].text)
```

The model never runs anything itself. It outputs a structured request, and your program is in control.

## 2. Embeddings

An **embedding** turns text into a **vector** (a list of hundreds of numbers) so that **similar meaning = nearby vectors**. "low on O-negative" lands near "shortage of O- blood" even though they share few words.

**Cosine similarity** measures how closely two vectors point in the same direction (1 = same, 0 = unrelated):

```python
import numpy as np
def cosine(a, b):
    return float(np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b)))
```

```python
from sentence_transformers import SentenceTransformer
model = SentenceTransformer("all-MiniLM-L6-v2")            # small, runs on a laptop, no API
docs = ["O- stock is critically low at City Hospital", "Quarterly staff meeting notes", "Reggae night on Friday"]
doc_vecs = model.encode(docs, normalize_embeddings=True)    # normalized → dot product = cosine

q_vec = model.encode(["Which hospital is short of O negative?"], normalize_embeddings=True)[0]
scores = doc_vecs @ q_vec
print(docs[int(scores.argmax())])                           # the stock alert
```

- **Chunking:** split long documents into pieces (about 200–500 tokens, slight overlap) because one vector per whole document blurs the meaning. Smaller chunks = precise but lose context. Bigger = context but noisy.
- **Vector store:** database that finds nearest vectors fast (**pgvector** in Postgres, FAISS, Chroma). Uses approximate nearest-neighbour search.
- Claude itself doesn't produce embeddings. You use an embedding model (an open one like the above, or a provider's API).

## 3. RAG: Retrieval-Augmented Generation

**The problem:** the model doesn't know your private or current data and may make things up.
**The fix:** retrieve relevant facts at question time, put them **in the prompt**, and tell the model to answer from them.

```text
Index (once):   documents → chunk → embed → store in vector DB
Question:       question → embed → find top-k similar chunks
                → prompt = "Answer using ONLY this context, cite sources:\n{chunks}\n\nQ: {question}"
                → LLM → answer with citations
```

```python
def answer(question, k=4):
    qv = embed(question)
    hits = vector_store.search(qv, top_k=k)                     # list of (text, source)
    context = "\n\n".join(f"[{i+1}] ({src}) {txt}" for i, (txt, src) in enumerate(hits))
    prompt = (f"Use only the context below. If the answer isn't there, say you don't know. "
              f"Cite sources like [1].\n\nContext:\n{context}\n\nQuestion: {question}")
    r = client.messages.create(model="claude-sonnet-5-5", max_tokens=600,
                               messages=[{"role": "user", "content": prompt}])
    return r.content[0].text
```

**Improving RAG:**
- **Hybrid search:** keyword (BM25) + vector, because exact IDs and names need keywords.
- **Reranking:** retrieve 20, then use a stronger model to pick the best 4.
- **Query rewriting** for vague questions, **metadata filters** (date, hospital).
- **Say "I don't know"** when retrieval is weak.

**Evaluating RAG:** two separate questions: (1) **Retrieval:** did the right chunk come back (recall@k)? (2) **Generation:** is the answer **faithful** to the chunks (no invention)? Build a small test set of 20–50 question/answer pairs.

**When retrieval returns the wrong chunk:** check chunking, add hybrid search or reranking, filter by metadata, raise k, and instruct the model to refuse when the context doesn't contain the answer.

### Live data sources vs a static index

Your project answered from **five live data sources**. Be precise about it: live sources (APIs, databases) are usually accessed with **tool calls** at question time. A vector index is for **documents you embedded in advance**. Know which of your five were which, and what "RAG" meant in your design. Both are valid: just describe them accurately.

## Interview traps

- "The model remembers the conversation": no, **you** resend history every call.
- "RAG removes hallucination": it **reduces** it. The model can still misread or ignore context.
- "Bigger chunk size is always better": it trades precision for context.
- Mixing up embeddings (for search) and the generator LLM. They are different models.

## Check yourself

<details><summary>What is a context window?</summary>

The maximum number of tokens (input plus output) the model can consider in one call. The API is stateless, so conversation history counts against it each time.
</details>

<details><summary>Describe tool calling step by step.</summary>

You send tool definitions. The model replies with a structured tool request (`stop_reason: tool_use`). Your code runs the function and sends back a `tool_result`. The model then writes the final answer using it.
</details>

<details><summary>Why does similar meaning mean nearby vectors?</summary>

The embedding model is trained so that texts used in similar contexts get similar vectors, so cosine similarity captures semantic closeness.
</details>

<details><summary>Why chunk documents?</summary>

One vector for a long document blurs many topics. Chunks give focused vectors and let you pass only the relevant parts to the LLM.
</details>

<details><summary>How does RAG reduce hallucination, and when does it fail?</summary>

It gives the model real source text to answer from and lets it cite. It fails when retrieval returns the wrong or incomplete chunks, or the model ignores the context.
</details>

## Build today (hand-written, AI off)

Write a small Q&A command-line bot over 3 text sources (for example three markdown files). Chunk them yourself, embed with `sentence-transformers`, search with NumPy cosine similarity, and call the Claude API with the retrieved chunks, asking for citations. Add one tool-calling example (`get_stock`) to a second script. Test five questions, including one whose answer is **not** in the data. It must say it doesn't know.
