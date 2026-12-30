# LinkedIn post draft

I built ManualMate: a RAG assistant that makes technical documentation easier to explore.

Starting from a course exercise about vehicle warning messages, I expanded the idea into a runnable portfolio project with a web interface and inspectable source passages.

What I implemented:
• HTML ingestion and overlapping text chunks
• Semantic retrieval with OpenAI embeddings
• GPT-4o mini explanations with source citations
• Local embedding caching and citation ID validation
• A no-key excerpt demo, automated tests, and a LangChain companion notebook

One lesson: a convincing answer is not enough. Users need to see the source, and the system needs to acknowledge when the document cannot answer the question.

The included data is clearly labeled fictional. This is an educational prototype, not vehicle diagnostic software.

Code: https://github.com/quenumalfred-stack/manualmate

#Python #RAG #GenerativeAI #OpenAI #LangChain #LearningInPublic

---

## Publish to a new GitHub repository

Create an empty repository named `manualmate` in your GitHub account. From this project folder:

```sh
git init
git add .
git status --short
# Verify no .env.local, cache, or third-party manual is staged.
git commit -m "Build ManualMate source-grounded documentation assistant"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/manualmate.git
git push -u origin main
```

Suggested description: Source-grounded technical documentation assistant with semantic retrieval, OpenAI generation, citations, and a no-key local demo.

Suggested topics: python, rag, openai, semantic-search, technical-documentation, portfolio, langchain.

Add `docs/preview.jpg` to the repository README after capturing the running interface, or use it as your LinkedIn post image if included in this package.
