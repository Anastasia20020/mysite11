# mysite11

Django-приложение, упакованное в Docker и запускаемое через Docker Compose.

## Локальный запуск

```bash
poetry install
poetry run python manage.py migrate
poetry run python manage.py runserver
```

## Запуск через Docker Compose

```bash
docker compose up --build -d
```

Приложение будет доступно по адресу:

http://localhost:8000/
