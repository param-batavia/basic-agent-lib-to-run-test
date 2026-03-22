# agent-demo

A tiny Python project that is intentionally **partially implemented**.

This repository is meant to simulate a real codebase where AI agents can:
- ship incremental features,
- add tests,
- refactor safely,
- and extend TODO scaffolding over time.

## Stack

- Python 3.11+
- [uv](https://docs.astral.sh/uv/) for environment + commands
- pytest for tests

## Quick start

```bash
uv sync --dev
uv run agent-demo add "learn ai agents"
uv run agent-demo list
uv run agent-demo done 1
uv run agent-demo stats
uv run pytest
```

## Current implemented features

- In-memory task management
- Create/list/complete tasks
- Basic filtering (`all`, `open`, `done`)
- Simple stats output

## Intentionally unfinished (for future implementation)

- Persistent storage backend (file/db)
- Delete/update task flows
- Priority + due dates
- Search, sorting, and pagination
- Import/export commands
- Multi-user support
- Rich CLI UX and error types

## Suggested extension work

1. Replace in-memory repository with JSON-backed repository
2. Add `delete` command
3. Add `priority` field and sorting
4. Add tests for edge cases + invalid user input
5. Add CI with lint/type-check/test jobs
