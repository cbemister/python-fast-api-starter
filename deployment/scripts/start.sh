#!/bin/bash
set -e

echo "Starting FastAPI Starter application..."

# Start nginx in the background
nginx &

# Wait for nginx to start
sleep 2

# Run database migrations if in JWT mode
if [ "$AUTH_MODE" = "jwt" ]; then
    echo "Running database migrations..."
    alembic upgrade head
fi

# Start the FastAPI application
echo "Starting FastAPI server..."
exec uvicorn main:app --host 0.0.0.0 --port 8000 --workers 1
