# Inkdesk Repository Guide

Inkdesk is a local-first Knowledge Context Runtime for R&D work. The topic knowledge board (`/app/wiki`) is the primary product surface. Vault Markdown is the long-term source of truth; file indexes and SQLite projections are rebuildable derived state.

Inkdesk implements the undergraduate thesis 「面向 Coding Agent 的代码仓库知识中心」. The current scope is the knowledge board, graph indexing, knowledge health, task intake, and task context assembly. DAG workflow execution, technical-solution Skill execution, Harness auditing, and Run inspection are outside the current project and have been removed. The graph layout library remains a visualization dependency only.

## Project Workflow Policy

- Follow this repository guide and the user's task directly; do not route work through a global workflow router.

## Engineering Rules

- Keep changes scoped to the thesis product path.
- Do not introduce a PostgreSQL business database for the knowledge board.
- Keep derived indexes rebuildable and Vault Markdown authoritative.
- Never commit secrets or credentials.
- Keep `.env*.example` files synchronized with required environment variables.