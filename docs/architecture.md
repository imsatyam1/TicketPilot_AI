# Architecture

The backend separates HTTP routes (`api`), request/response contracts (`schemas`),
deterministic orchestration (`services`), persistence (`repositories`, `models`,
`db`), and external integrations (`providers`). AI prompts, graph workflows,
tools, retrieval, and background jobs have dedicated packages so those concerns
can be added without coupling them to API handlers.
