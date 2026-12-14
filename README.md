# ia-support-triage

API para triagem de mensagens de atendimento ao cliente. As mensagens são salvas no banco e classificadas por IA (categoria, prioridade e resumo).

Projeto em desenvolvimento.

## Tecnologias

- Python 3.12+
- FastAPI
- PostgreSQL
- SQLAlchemy e Alembic
- uv
- Docker Compose

## Como rodar

Pré-requisitos: Docker e uv.

```bash
cp .env.example .env
docker compose up -d
uv sync
uv run fastapi dev src/app/main.py
```

A documentação da API fica em http://localhost:8000/docs.
