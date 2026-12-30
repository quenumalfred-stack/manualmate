# Verification record — December 30, 2026

- Python 3.15.3: 9 retrieval pipeline unit tests passed.
- JavaScript syntax: `node --check static/app.js` passed.
- Browser: local excerpt question returned the expected filter passage with expandable source panels; new-question control restored the welcome view.
- Responsive layout inspected at the narrow default browser width and at 1440 × 1050.
- HTTP smoke test: local demo returned two passages.
- Live OpenAI smoke test: query embedding, document embeddings, and GPT-4o mini Responses API generation succeeded using the authorized existing key. Answer included a valid [S1] citation. No key was copied into the project.
- Python's default certificate lookup initially failed; the macOS system CA bundle resolved it with TLS verification enabled.
- Course notebook: source compiled and JSON parsed; not executed because the actual course manual and optional LangChain environment were not supplied. It has no claimed output for the real MG manual.

Tests do not establish automotive correctness or production readiness. Citation ID validation checks references, not whether every generated statement is entailed by the source. The sample remains fictional.
