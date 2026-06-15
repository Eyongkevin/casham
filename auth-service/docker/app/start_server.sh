#!/bin/sh

echo "Waiting for PostgreSQL..."

while ! nc -z ${DB_HOST:-auth-db} ${DB_PORT:-5432}; do
    sleep 1
done

echo "PostgreSQL is ready."

exec gunicorn \
    --bind 0.0.0.0:5000 \
    --workers 2 \
    --threads 4 \
    --timeout 120 \
    wsgi:app