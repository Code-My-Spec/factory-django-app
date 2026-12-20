FROM python:3.14-slim
COPY --from=ghcr.io/astral-sh/uv:0.9 /uv /usr/local/bin/uv
WORKDIR /app
COPY pyproject.toml uv.lock ./
RUN uv sync --frozen --no-dev
COPY . .
RUN uv run --no-dev python manage.py collectstatic --noinput
ENV DEBUG=0 DATABASE_PATH=/data/db.sqlite3
EXPOSE 8000
CMD ["sh", "-c", "uv run --no-dev python manage.py migrate --noinput && uv run --no-dev gunicorn config.wsgi --bind 0.0.0.0:8000"]
