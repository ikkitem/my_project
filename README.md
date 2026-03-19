
# FastAPI + Postgres (dev)

Запуск через Docker:
1. Скопировать app/.env.example -> app/.env и при необходимости изменить.
2. docker compose up --build

Локально:
1. python -m venv .venv
2. source .venv/bin/activate
3. pip install -r app/requirements.txt
4. export DATABASE_URL=postgresql+psycopg2://postgres:postgres@localhost:5432/appdb
5. uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
