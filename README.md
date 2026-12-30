# ManualMate
### Less searching. More understanding.

A source-grounded assistant for technical documentation. Turn a local HTML manual into searchable passages, ask a question, and inspect the evidence behind the response.

**Python · OpenAI · RAG · HTML parsing · Semantic search · Accessible web UI**

![ManualMate interface](docs/preview.jpg)

## Run in 30 seconds

Requires Python 3.10+. The web app has **no third-party runtime dependencies**.

```sh
python3 server.py
```

Open http://127.0.0.1:8000. Local excerpt mode works without a key or network access (the optional Google font falls back to system fonts).

For OpenAI mode, copy `.env.example` to `.env.local` and set your own `OPENAI_API_KEY`, or use an existing env file:

```sh
python3 server.py --env-file /absolute/path/to/.env.local
```

Select **OpenAI · semantic RAG** in the sidebar. API charges apply. The server keeps the key out of the browser. The app sends document chunks to the embeddings API, and the question plus retrieved passages to the Responses API. Embeddings are cached locally; response storage is disabled in the request. `.env` files and the embedding cache are ignored by Git.

## Bring the actual manual

The screenshots that inspired this project did not include `mg-zs-warning-messages.html`. The repository therefore includes **original fictional sample content**, not a reconstructed manufacturer manual. Its output is not verified vehicle guidance.

Supply your own authorized HTML file:

```sh
python3 server.py --manual /absolute/path/to/mg-zs-warning-messages.html
```

Restart after changing the file. Do not redistribute third-party manuals unless permitted. The uploaded course file's expected location is ignored by Git by default.

## How it works

```mermaid
flowchart LR
  A[Local HTML] --> B[Parse visible text]
  B --> C[Overlapping chunks with source IDs]
  C --> D[Cached OpenAI embeddings]
  Q[Question] --> E[Query embedding]
  D --> F[Cosine similarity top 3]
  E --> F
  F --> G[GPT-4o mini / Responses API]
  G --> H[Answer and inspectable citations]
```

The local demo uses normalized keyword overlap and returns excerpts without AI generation. OpenAI mode uses `text-embedding-3-small` and `gpt-4o-mini`. The generator is instructed to use retrieved text only and treat document content as untrusted data. Citation IDs are checked against retrieved chunks. These measures reduce errors; they do not prove that every claim is supported. Similarity values are **not confidence scores**. The retrieval threshold is a demonstration heuristic, not a calibrated safety boundary.

## Course companion

`notebooks/course_solution.ipynb` follows the screenshots' LangChain + Chroma workflow and stores the response in **`answer`**. It requires the actual course manual and optional dependencies in `requirements-course.txt`. The included sample cannot establish the correct answer to the real MG warning question.

The portfolio app deliberately uses an explicit, small retrieval pipeline so that ingestion, ranking, caching, and generation are easy to inspect. The notebook demonstrates the equivalent LangChain approach.

## Tests

```sh
python3 -m unittest discover -s tests -v
node --check static/app.js
```

Tests cover HTML cleaning, chunk boundaries, filter terminology, retrieval abstention, embedding cache reuse, request privacy settings, and citation validation. Unit tests mock API calls and require no key. See `docs/VALIDATION.md` for the actual verification record.

## Scope and next steps

This is a local portfolio proof of concept, not an in-vehicle system. It binds to loopback and has no authentication, multi-user isolation, public rate limiting, or persistent conversation memory. Do not expose it directly to the internet. Public hosting needs authentication, abuse controls, request budgets, and stronger operational testing. HTML parsing handles ordinary text content; complex tables and PDF layouts need dedicated ingestion. Follow-up questions should include the full context because each request is independent.

Future work: evaluation against an authorized manual, hybrid retrieval, section-aware chunking, calibrated abstention, and deployment with authenticated access.

## Share

See `docs/LINKEDIN.md` for an editable post and GitHub publishing commands. Replace the repository placeholder before posting. Inspired by the DataCamp exercise **Building RAG Chatbots for Technical Documentation**; implementation and fictional demo text are original. No affiliation with MG or DataCamp.

Code and original sample content are MIT licensed.

## API references

Implemented against the official [text generation guide](https://developers.openai.com/api/docs/guides/text) and [embeddings guide](https://developers.openai.com/api/docs/guides/embeddings).
