# Resume Learning Path: every concept in your 3 resumes, in order

Source: Software Engineer, FDE/Solutions and AI Engineer resume versions (they share about 90% of the same content).

**How to use this:** Do the phases in order. Each phase builds on the one before. For every step you get four things:
- **Learn**: the concepts
- **Resume link**: the bullet it backs up
- **Build**: a small project that proves you understand it
- **Can you explain?**: the question an interviewer will ask. If you can't answer it out loud, you're not done.

Rough pace: 8-10 hrs/week is about 24 weeks total. Skip a step only if you can already pass its "Can you explain?" check.

---

## Master concept list (what's actually on the resumes)

| Area | Concepts |
|---|---|
| Core CS | Data Structures & Algorithms, OOP, System Design, Data Processing at Scale |
| Web basics | HTML, CSS, responsive design, JavaScript, PHP |
| Frontend | TypeScript, React, reusable components |
| Backend | Node.js, Express, REST APIs, FastAPI, PostgreSQL, Supabase |
| Mobile/hybrid | Capacitor (web app to iOS/Android) |
| DevOps | Git, CI/CD, AWS |
| ML | Python ML models, forecasting (time series), LSTM, BERT, deep learning, NLP, computer vision, reinforcement learning |
| LLM apps | LLM APIs (Claude), embeddings, RAG, MCP tools, multimodal/voice, AI guardrails, on-device LLMs |
| Systems | Job queues / async work, latency optimization |
| Native/graphics | Swift, macOS apps, Direct3D 12, Apple Metal, Apple Silicon |
| AI-assisted dev | AI coding agents, Claude Code |
| Non-technical | Leading a team, stakeholder interviews, training users, beta testing, presenting |

---

## Phase 0: Foundations (Weeks 1-3)

### Step 0.1: Terminal, Git, and GitHub
- **Learn:** shell basics, commits, branches, merging, rebasing, pull requests, resolving conflicts
- **Resume link:** "set up Git and CI/CD"; "shared codebase"
- **Resources:** *The Missing Semester* (MIT, free); *Pro Git* book chapters 1-3
- **Build:** a repo where you make a branch, open a PR, and deliberately resolve a merge conflict
- **Can you explain?** What's the difference between merge and rebase? What happens during a conflict?

### Step 0.2: Data Structures & Algorithms
- **Learn:** arrays, hash maps, stacks, queues, linked lists, trees, graphs, heaps; sorting, binary search, recursion, BFS/DFS, dynamic programming basics; Big-O
- **Resume link:** coursework line. This is also the interview gate.
- **Resources:** CS50x or *Grokking Algorithms* for intuition, then NeetCode 150 for practice
- **Build:** solve about 3 problems/week and write the pattern name next to each (two pointers, sliding window, etc.)
- **Can you explain?** Why is a hash map lookup O(1) on average? When would you pick a queue over a stack?

### Step 0.3: Object-Oriented Programming
- **Learn:** classes, encapsulation, inheritance, polymorphism, interfaces, composition vs inheritance, SOLID basics
- **Resume link:** coursework line
- **Resources:** *Head First Design Patterns* (intro chapters); refactoring.guru
- **Build:** model a blood-bank domain (Donor, Donation, Hospital, Inventory) as classes
- **Can you explain?** Why prefer composition over inheritance?

---

## Phase 1: Web fundamentals (Weeks 3-5)

### Step 1.1: HTML + CSS + responsive design
- **Learn:** semantic HTML, the box model, flexbox, grid, media queries, mobile-first design
- **Resume link:** "responsive 25-page site for phone and desktop"
- **Resources:** MDN Learn Web Development; Kevin Powell on YouTube (CSS)
- **Build:** a 5-page responsive site that works at 360px and at 1440px
- **Can you explain?** How does a media query work? When do you use flexbox vs grid?

### Step 1.2: JavaScript (the language)
- **Learn:** variables and scope, closures, `this`, prototypes, promises, `async/await`, the event loop, DOM, `fetch`, ES modules
- **Resume link:** "JavaScript, HTML, CSS, and PHP"
- **Resources:** javascript.info (the whole thing is free)
- **Build:** a page that fetches from a public API and renders a list with loading and error states
- **Can you explain?** What is the event loop? What's a closure?

### Step 1.3: How the web works + PHP
- **Learn:** HTTP methods, status codes, headers, cookies, DNS, TLS/HTTPS, client vs server rendering; PHP basics (server-side scripts, forms, sessions)
- **Resume link:** "first public website ... PHP"
- **Resources:** MDN "How the web works"; PHP The Right Way
- **Build:** a contact form handled by a PHP script that validates input and stores it
- **Can you explain?** What happens between typing a URL and seeing a page?

---

## Phase 2: Modern frontend (Weeks 5-8)

### Step 2.1: TypeScript
- **Learn:** types, interfaces, generics, union types, type narrowing, `strict` mode, typing API responses
- **Resume link:** "Shipped TypeScript and React features for Mello FM"
- **Resources:** the official TypeScript Handbook; Matt Pocock's Total TypeScript beginner tutorials
- **Build:** convert your Step 1.2 page to TypeScript
- **Can you explain?** Why does TypeScript help on a team? What is `unknown` vs `any`?

### Step 2.2: React
- **Learn:** components, props, state, hooks (`useState`, `useEffect`, `useMemo`, custom hooks), lists and keys, forms, context, data fetching, rendering lifecycle
- **Resume link:** "reusable UI components that let listeners browse events"; "React frontend"
- **Resources:** react.dev (the official "Learn" section)
- **Build:** an events browser with search, filters, and a reusable `EventCard` component
- **Can you explain?** What triggers a re-render? What makes a component "reusable"?

### Step 2.3: Capacitor (web to mobile)
- **Learn:** how a webview-wrapped app works, native plugins, `cap sync`, building for iOS/Android, web vs native differences
- **Resume link:** "website and the Capacitor app"
- **Resources:** capacitorjs.com docs
- **Build:** wrap your events app and run it in a simulator
- **Can you explain?** What does Capacitor do vs React Native? Why one codebase for web and app?

---

## Phase 3: Backend and databases (Weeks 8-12)

### Step 3.1: Node.js + Express + REST APIs
- **Learn:** the Node runtime, Express routing, middleware, request validation, error handling, REST design (resources, verbs, status codes, pagination), authentication basics (sessions vs JWT)
- **Resume link:** "Node.js and Express REST APIs"
- **Resources:** Node.js docs; Express docs; the REST chapter of *Web API Design* (Apigee, free)
- **Build:** a CRUD API for blood-donation records with validation and auth
- **Can you explain?** What is middleware? What makes an API "RESTful"? PUT vs PATCH?

### Step 3.2: SQL + PostgreSQL
- **Learn:** tables, primary and foreign keys, joins, indexes, transactions (ACID), normalization, `EXPLAIN`, migrations
- **Resume link:** "PostgreSQL" appears in all three jobs
- **Resources:** *PostgreSQL Tutorial* (postgresqltutorial.com); *SQLBolt*; "Use the Index, Luke"
- **Build:** design a schema for donors, donations, hospitals, and inventory; write the joins for "which hospital runs low next week"
- **Can you explain?** What does an index do, and what does it cost? What is a transaction?

### Step 3.3: Supabase
- **Learn:** Postgres as a service, auth, Row Level Security (RLS), the auto-generated API, realtime subscriptions, storage, edge functions
- **Resume link:** "Supabase PostgreSQL ... one staff post shows on both"
- **Resources:** Supabase docs (quickstart, RLS guide)
- **Build:** an `events` table that your React site and Capacitor app both read, with RLS so only staff can write
- **Can you explain?** How can one table feed both web and app? What does RLS protect?

### Step 3.4: FastAPI (Python backend)
- **Learn:** path operations, Pydantic models, dependency injection, `async def` endpoints, background tasks, auto-generated OpenAPI docs
- **Resume link:** "Python and FastAPI" in the voice assistant
- **Resources:** FastAPI official tutorial (it's excellent)
- **Build:** port a piece of your Express API to FastAPI
- **Can you explain?** Why FastAPI over Flask? What does Pydantic validate?

---

## Phase 4: Cloud, delivery, and system design (Weeks 12-15)

### Step 4.1: CI/CD
- **Learn:** pipelines, build/test/deploy stages, GitHub Actions, environments and secrets, deploy strategies (rolling, blue/green)
- **Resume link:** "CI/CD that cut bug fix time from two days to four hours"
- **Resources:** GitHub Actions docs
- **Build:** a workflow that runs tests on every PR and deploys on merge to `main`
- **Can you explain?** Why did CI/CD cut fix time that much? (Answer: small automated deploys, fast feedback, easy rollback.)

### Step 4.2: AWS essentials
- **Learn:** IAM, EC2, S3, RDS (hosted Postgres), VPC basics, Lambda, CloudWatch; cost awareness
- **Resume link:** "PostgreSQL hosted on AWS"
- **Resources:** AWS Cloud Practitioner course, then the Solutions Architect Associate material
- **Build:** deploy your Express API on EC2 (or App Runner) with RDS Postgres behind it
- **Can you explain?** What's the difference between EC2 and Lambda? Why is IAM least-privilege important?

### Step 4.3: System Design
- **Learn:** load balancing, caching, database scaling (replication, sharding), queues, CDNs, consistency vs availability, back-of-envelope estimates
- **Resume link:** coursework line; also covers the job queue
- **Resources:** *Designing Data-Intensive Applications* (Kleppmann); the *System Design Primer* (GitHub)
- **Build:** draw and defend a design for the blood bank system serving 3 hospitals, then 300
- **Can you explain?** What breaks first as traffic grows, and how do you fix it?

### Step 4.4: Data Processing at Scale
- **Learn:** batch vs stream processing, MapReduce, Spark/PySpark, partitioning, columnar formats (Parquet), data pipelines
- **Resume link:** coursework line
- **Resources:** *Spark: The Definitive Guide* (intro chapters); Databricks free tutorials
- **Build:** process a 1GB+ CSV with PySpark and compare to plain pandas
- **Can you explain?** Why can't one machine always do the job? What does a shuffle cost?

---

## Phase 5: Machine learning core (Weeks 15-19)

### Step 5.1: Python for data and ML
- **Learn:** NumPy, pandas, matplotlib, Jupyter, virtual environments
- **Resume link:** "Python machine learning models"
- **Resources:** *Python for Data Analysis* (McKinney); Kaggle's free micro-courses
- **Build:** clean and explore a donation-style dataset
- **Can you explain?** What does a vectorized operation buy you?

### Step 5.2: Classical machine learning
- **Learn:** supervised vs unsupervised, regression and classification, train/validation/test splits, overfitting and bias/variance, regularization, cross-validation, metrics (accuracy, precision, recall, F1, MAE/RMSE), feature engineering, gradient boosting
- **Resume link:** "Trained Python machine learning models on 10,000+ donation records"
- **Resources:** Andrew Ng's *Machine Learning Specialization*; scikit-learn docs
- **Build:** a model that predicts next-week demand from synthetic donation data
- **Can you explain?** How do you know a model isn't overfitting? Why is accuracy a bad metric for rare shortages?

### Step 5.3: Time-series forecasting
- **Learn:** trend and seasonality, lag features, rolling windows, walk-forward validation (no data leakage), baselines (naive, moving average), then ARIMA/Prophet/gradient boosting/LSTM
- **Resume link:** "predict blood shortages seven days out"
- **Resources:** *Forecasting: Principles and Practice* (Hyndman, free online)
- **Build:** a 7-day-ahead forecast and a comparison against a naive baseline
- **Can you explain?** Why can't you shuffle time-series data when splitting? How do you prove the model beats a simple baseline?

---

## Phase 6: Deep learning, NLP and vision (Weeks 19-23)

### Step 6.1: Neural network fundamentals
- **Learn:** neurons, layers, activation functions, loss, backpropagation, gradient descent, optimizers (Adam), batch norm, dropout, PyTorch basics
- **Resume link:** "Deep Learning" coursework
- **Resources:** Karpathy's *Neural Networks: Zero to Hero*; fast.ai Practical Deep Learning
- **Build:** a small network from scratch, then the same one in PyTorch
- **Can you explain?** What does backprop actually compute?

### Step 6.2: Sequence models: RNN to LSTM
- **Learn:** why plain RNNs forget (vanishing gradients), LSTM gates (forget/input/output), sequence-to-label tasks
- **Resume link:** "LSTM ... models that detect distress"
- **Resources:** Chris Olah's *Understanding LSTM Networks* (blog)
- **Build:** an LSTM that classifies sequences (sensor or text)
- **Can you explain?** What problem do LSTM gates solve?

### Step 6.3: Transformers and BERT
- **Learn:** tokenization, attention and self-attention, the encoder vs decoder split, pretraining vs fine-tuning, BERT's masked language modeling
- **Resume link:** "BERT models"; NLP coursework
- **Resources:** Jay Alammar's *The Illustrated Transformer*; Hugging Face LLM/NLP course; Karpathy's "Let's build GPT"
- **Build:** fine-tune BERT for text emotion/distress classification with Hugging Face
- **Can you explain?** Why did attention beat RNNs? Why fine-tune instead of train from scratch?

### Step 6.4: Multimodal fusion
- **Learn:** combining modalities (text + audio + physiological/numeric), early vs late fusion
- **Resume link:** "across three data types" (AI Engineer resume)
- **Build:** fuse a text embedding and a numeric-signal embedding into one classifier
- **Can you explain?** What are the three data types, and how did you combine them? (Know your own project answer cold.)

### Step 6.5: Computer vision + Reinforcement learning (coursework)
- **Learn (CV):** convolutions, CNNs, image classification, transfer learning
- **Learn (RL):** states/actions/rewards, Q-learning, policy gradients, exploration vs exploitation
- **Resources:** Stanford CS231n notes; Sutton & Barto (chapters 1-6) or David Silver's lectures
- **Build:** a CNN on a small image dataset; Q-learning on a Gymnasium environment
- **Can you explain?** What is a convolution doing? What is the exploration-exploitation tradeoff?

---

## Phase 7: LLM application engineering (Weeks 23-27). This is the heart of your agent project.

### Step 7.1: LLM APIs
- **Learn:** messages, system prompts, tokens and context windows, temperature, streaming, tool/function calling, cost and latency
- **Resume link:** "Claude LLM APIs"
- **Resources:** Anthropic docs (docs.claude.com), "Build with Claude" section
- **Build:** a CLI chatbot with streaming and one tool
- **Can you explain?** What is a context window? How does tool calling work step by step?

### Step 7.2: Embeddings + vector search
- **Learn:** what an embedding is, cosine similarity, chunking, vector stores (pgvector, FAISS), approximate nearest neighbors
- **Resume link:** "embeddings for search" (Clippy); the RAG retrieval step
- **Resources:** Hugging Face sentence-transformers docs; pgvector README
- **Build:** semantic search over your own notes
- **Can you explain?** Why does similar meaning mean nearby vectors? Why chunk documents?

### Step 7.3: RAG (Retrieval-Augmented Generation)
- **Learn:** the pipeline (ingest, chunk, embed, retrieve, rerank, generate with citations), hybrid search (BM25 + vectors), grounding, evaluating RAG (retrieval hit-rate, faithfulness)
- **Resume link:** "RAG ... instead of guessing" / "grounded answers from five live data sources"
- **Resources:** Anthropic's contextual-retrieval post; LlamaIndex or LangChain docs for concepts only
- **Build:** a Q&A bot over three different sources with source citations
- **Can you explain?** How does RAG reduce hallucination? What do you do when retrieval returns the wrong chunk?

### Step 7.4: MCP (Model Context Protocol) and tool use
- **Learn:** MCP servers, tools, resources, prompts, transports, how an agent loop decides which tool to call, error handling, security of tool access
- **Resume link:** "MCP tools"; "five live data sources"
- **Resources:** modelcontextprotocol.io (spec and tutorials); the official Python SDK
- **Build:** write an MCP server that exposes one live data source (weather, calendar, a database) and call it from Claude
- **Can you explain?** What problem does MCP solve vs hand-written API wrappers?

### Step 7.5: AI safety guardrails
- **Learn:** input/output filtering, PII and secret detection (regex + entropy checks + classifiers), prompt injection, least-privilege for tools, false positive vs false negative tradeoffs
- **Resume link:** "guardrails that block passwords, API keys, and one-time codes"
- **Resources:** OWASP Top 10 for LLM Applications; the detect-secrets library for the pattern ideas
- **Build:** a filter that detects API keys, OTP-like digit strings, and password-field copies
- **Can you explain?** What are the failure modes of regex-based detection? Which error is worse here, blocking a safe copy or storing a secret?

### Step 7.6: Voice and multimodal pipelines
- **Learn:** speech-to-text, text-to-speech, streaming audio, end-to-end latency budgets, wake/turn-taking
- **Resume link:** "voice AI assistant", "Multimodal AI Agent Runtime"
- **Resources:** Whisper docs; any TTS provider docs; WebRTC/Web Audio basics
- **Build:** push-to-talk: mic, transcription, LLM answer, spoken reply
- **Can you explain?** Where does latency come from in each stage?

### Step 7.7: Job queues and async work (your 20s to 7s improvement)
- **Learn:** why queues exist, producers/consumers/workers, Celery or RQ with Redis, retries and idempotency, async I/O, parallelizing independent API calls, caching, streaming partial replies, measuring (p50/p95 latency)
- **Resume link:** "cut reply wait from 20 to 7 seconds with a job queue"
- **Resources:** FastAPI background tasks docs; Celery or RQ docs; Redis basics
- **Build:** fetch five data sources in parallel behind a queue and measure before/after
- **Can you explain?** Why did a queue make replies faster? (Be careful: a queue by itself doesn't speed things up. Parallelism, offloading and not blocking the request do. Be ready to say exactly which of those it was.)

---

## Phase 8: Native apps and graphics (Weeks 27-32)

### Step 8.1: Swift and macOS apps
- **Learn:** Swift syntax, optionals, structs vs classes, SwiftUI, AppKit basics, `NSPasteboard` (clipboard), menu bar apps, persistence (SwiftData/Core Data), privacy permissions
- **Resume link:** Clippy
- **Resources:** Apple's *SwiftUI tutorials*; *100 Days of SwiftUI* (Hacking with Swift)
- **Build:** a menu bar app that logs clipboard text for 24 hours and then purges it
- **Can you explain?** How do you watch the clipboard on macOS? How did you enforce the 24-hour expiry?

### Step 8.2: On-device LLMs
- **Learn:** quantization, model size vs RAM, Core ML / MLX / llama.cpp, Apple's on-device frameworks, privacy benefits, latency tradeoffs
- **Resume link:** "on-device LLM search using embeddings"
- **Resources:** MLX docs; Apple Core ML docs; llama.cpp README
- **Build:** run a small embedding model locally and search clipboard history with it
- **Can you explain?** Why on-device for a clipboard? What did you give up compared with a cloud model?

### Step 8.3: Graphics APIs: Direct3D 12 and Metal
- **Learn:** the GPU pipeline (vertex, rasterization, fragment), command queues/lists, pipeline state objects, resource barriers and heaps, shaders (HLSL vs MSL), root signatures vs argument buffers
- **Resume link:** "graphics layer that maps Direct3D 12 to Apple's Metal"
- **Resources:** Apple Metal docs and *Metal by Tutorials*; Microsoft D3D12 docs and samples; learnopengl.com for GPU concepts
- **Build:** a rotating triangle in Metal; read how a D3D12 triangle sample differs
- **Can you explain?** Name three D3D12 concepts that have no one-to-one Metal equivalent. How do you translate HLSL to MSL?

### Step 8.4: Translation layers and Apple Silicon
- **Learn:** how compatibility layers work (Wine, DXVK, MoltenVK, Apple's Game Porting Toolkit), CPU translation (Rosetta 2), ARM vs x86, unified memory, API call translation overhead
- **Resume link:** Apara, "Windows apps on Apple Silicon Macs"
- **Resources:** Wine docs and DXVK/MoltenVK READMEs (read the source structure); Apple's Game Porting Toolkit docs
- **Build:** read the DXVK repo and write a one-page note on how it maps a D3D call to Vulkan
- **Can you explain?** What does the layer translate, and where does performance get lost?

---

## Phase 9: AI-assisted development + people skills (Weeks 32+, ongoing)

### Step 9.1: Working with AI coding agents
- **Learn:** writing precise prompts, giving context (CLAUDE.md-style project notes), reviewing diffs critically, tests as guardrails, small PRs, knowing when not to trust the output
- **Resume link:** "using AI coding agents to write new features"; "with help from Claude Code"
- **Resources:** Anthropic's Claude Code docs and best-practices page
- **Build:** have an agent implement a feature in your events app, then review and fix its output yourself
- **Can you explain?** How do you make sure agent-written code is correct and maintainable? What did you personally verify?

### Step 9.2: Team leadership, stakeholder discovery, training and presenting
- **Learn:** running requirement interviews, turning needs into tasks, standups and scoping, writing short user guides, teaching non-technical people, presenting results to a panel, handling tough questions
- **Resume link:** "Led a five-person team"; "interviewing 12+ coordinators"; "training 20+ staff"; "presented to a seven-member faculty panel"; "beta tests with 15+ users"
- **Resources:** *The Mom Test* (Rob Fitzpatrick); *The Pragmatic Programmer*; Toastmasters-style practice
- **Build:** write a 1-page STAR story for each bullet (Situation, Task, Action, Result with numbers)
- **Can you explain?** What did coordinators tell you that changed what you built?

### Step 9.3: Forward Deployed Engineer / Solutions mindset (for the FDE resume)
- **Learn:** scoping with customers, integrating into messy existing systems, fast prototyping, demoing, owning outcomes end to end, writing clear technical docs
- **Resources:** search "what is a forward deployed engineer" (Palantir's engineering blog); *Working Backwards* for the customer-first mindset
- **Build:** a 10-minute demo script for your voice assistant aimed at a non-technical customer
- **Can you explain?** How is an FDE different from a typical SWE?

---

## Final check: the "defend every bullet" drill

For each resume bullet, write answers to these four questions:
1. **What** did you build or do? (one sentence)
2. **Why** was this approach chosen over the alternatives?
3. **How** does it work? (go one layer deeper than comfortable)
4. **What** would you do differently, and how did you measure the result?

Particular care for bullets with numbers: **20s to 7s**, **two days to four hours**, **10,000+ records**, **seven days out**, **12,000+ users**, **30+ peers**, **15+ beta users**. Know exactly how each was measured. If a number can't be backed up, soften or remove it before an interviewer asks.

## Suggested resume-to-resume overlap

- **Software Engineer resume** leans on Phases 1-4, 7.7 and 8.3-8.4
- **FDE/Solutions resume** leans on Phases 3, 7 (RAG, MCP), 9.2 and 9.3
- **AI Engineer resume** leans on Phases 5-7 and 8.2
