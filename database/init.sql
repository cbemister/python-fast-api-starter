-- Database initialization script
-- This script runs when the PostgreSQL container starts

-- Create database if it doesn't exist (for local development)
-- Note: This is handled by Docker environment variables in docker-compose.yml

-- Create extensions
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";
CREATE EXTENSION IF NOT EXISTS "citext";

-- Create indexes for better performance (these will be created by Alembic migrations)
-- This file serves as a reference for manual database setup if needed

-- Example: Create a function for updating timestamps
CREATE OR REPLACE FUNCTION update_updated_at_column()
RETURNS TRIGGER AS $$
BEGIN
    NEW.updated_at = CURRENT_TIMESTAMP;
    RETURN NEW;
END;
$$ language 'plpgsql';

-- Note: Actual table creation is handled by SQLAlchemy models and Alembic migrations
