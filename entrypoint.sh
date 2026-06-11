#!/bin/sh

# Rodar as migrations do Alembic
echo "Running Alembic migrations..."
poetry run alembic upgrade head

# Iniciar a aplicação
echo "Starting the application..."
poetry run uvicorn app.infrastructure.framework.FastAPI.main:app --host 0.0.0.0 --port 8000
