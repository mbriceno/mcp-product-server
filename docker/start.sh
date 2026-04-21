#!/bin/sh
set -e

# Wait for DB
echo "Waiting for database..."
python -c "
import socket
import time
while True:
    try:
        with socket.create_connection(('db', 5432), timeout=1):
            break
    except OSError:
        time.sleep(1)
"

echo "Database ready. Running migrations with Alembic..."
alembic upgrade head

echo "Database ready. Starting API..."
uvicorn src.main:app --host 0.0.0.0 --port 8000
