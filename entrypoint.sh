#!/bin/bash
# Ждём, пока БД поднимется
echo "Waiting for Postgres..."
while ! nc -z db 5432; do
  sleep 1
done
echo "Postgres started"

# Применяем миграции
python manage.py migrate --noinput

# Сбор статических файлов (опционально)
python manage.py collectstatic --noinput

# Запускаем сервер Django
exec "$@"
