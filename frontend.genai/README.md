# fnm.frontend.genai (Angular 17, standalone)

A lightweight Angular frontend for your GenAI mortgage delinquency + analytics project.

## Use cases included
- **Generate Athena SQL → Run** (text-to-SQL pipeline)
- **Classification** (risk/delinquency labels with rationale)
- **Summarization** (statements / cases)
- **RAG query** (policy/doc Q&A)
- **PII redaction** (masking strategies)
- **Sentiment analysis** (customer complaints)
- **Content moderation** (safety categories)
- **Embeddings generation** (preview vector, cosine distance)
- **Cost estimate** (token usage planning)
- **Batch inference** (multiple prompts in one go)
- **Tool-call planning** (JSON function call schema planning)
- **JSON-mode extraction** (strict schema output)
- **Explain SQL** (natural language explanation of a query)

Back-end endpoints expected (proxy to API Gateway or local server):
- `POST /api/generate-sql`
- `POST /api/run-sql`
- `POST /api/infer` (generic tasks: classification, summarization, rag_query, redaction, sentiment, moderate, embed, batch, cost_estimate, tool_plan, json_extract, sql_explain)

## Quick start
```bash
npm install
npm run start           # http://localhost:4200
# or proxy /api to API Gateway:
npm run start:proxy
```
