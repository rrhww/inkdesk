# Cognitive Map

## Product path

- `/app/wiki`: topic knowledge board and source-backed briefings.
- `/app/wiki/graph`: graph view over Vault and repository Markdown.
- `/app/tasks`: task intake, Context Pack assembly, and status transitions.
- `/app/health`: knowledge health signals and review actions.

## Backend

- `server/inkdesk_server/graph_index.py`: rebuildable Markdown graph index.
- `server/inkdesk_server/knowledge.py`: topic and briefing services.
- `server/inkdesk_server/knowledge_health.py`: derived health signals and review state.
- `server/inkdesk_server/tasks.py`: task lifecycle and context assembly.

DAG workflow execution, technical-solution execution, and Harness auditing have been removed. Dagre remains only for frontend graph layout.