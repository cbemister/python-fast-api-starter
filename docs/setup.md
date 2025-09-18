# Setup Guide

This guide will help you set up the FastAPI Starter project for local development and production deployment.

## Prerequisites

- Python 3.11+
- Node.js 18+
- Docker & Docker Compose
- PostgreSQL (or Neon account for cloud database)
- Git

## Local Development Setup

### 1. Clone the Repository

```bash
git clone <your-repo-url>
cd python-fast-api-starter
```

### 2. Environment Configuration

Copy the example environment file and configure it:

```bash
cp .env.example .env
```

Edit `.env` with your configuration:

```env
# For local development with mock auth
AUTH_MODE=mock
DATABASE_URL=postgresql://postgres:postgres@localhost:5432/fastapi_starter
SECRET_KEY=your-development-secret-key
DEBUG=true
```

### 3. Using Docker Compose (Recommended)

The easiest way to get started is using Docker Compose:

```bash
# Start all services
docker-compose up -d

# View logs
docker-compose logs -f

# Stop services
docker-compose down
```

This will start:
- PostgreSQL database on port 5432
- Redis on port 6379
- FastAPI backend on port 8000
- React frontend on port 3000

### 4. Manual Setup

If you prefer to run services manually:

#### Backend Setup

```bash
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run database migrations (if using JWT mode)
alembic upgrade head

# Start the server
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

#### Frontend Setup

```bash
cd frontend

# Install dependencies
npm install

# Start development server
npm run dev
```

#### Database Setup

If running PostgreSQL manually:

```bash
# Create database
createdb fastapi_starter

# Or using psql
psql -c "CREATE DATABASE fastapi_starter;"
```

## Authentication Modes

### Mock Authentication (Development)

Set `AUTH_MODE=mock` in your `.env` file. This provides:

- Pre-configured test users:
  - Username: `admin`, Password: `admin123` (admin user)
  - Username: `user`, Password: `user123` (regular user)
- No database required for authentication
- Instant setup for frontend development

### JWT Authentication (Production)

Set `AUTH_MODE=jwt` in your `.env` file. This provides:

- Real user registration and login
- JWT token-based authentication
- Database-backed user management
- Password hashing and security

## Database Configuration

### Local PostgreSQL

```env
DATABASE_URL=postgresql://username:password@localhost:5432/fastapi_starter
```

### Neon (Cloud PostgreSQL)

1. Create a Neon account at [neon.tech](https://neon.tech)
2. Create a new project
3. Copy the connection string:

```env
DATABASE_URL=postgresql://username:password@ep-example.us-east-1.aws.neon.tech/neondb?sslmode=require
```

## Frontend Development

### CSS Modules

The frontend uses CSS Modules for styling. Create styles like:

```css
/* components/Button/Button.module.css */
.button {
  background: var(--color-primary);
  color: var(--color-text-inverse);
  border: none;
  border-radius: var(--radius-md);
  padding: var(--spacing-sm) var(--spacing-md);
}

.button:hover {
  background: var(--color-primary-hover);
}
```

Use in components:

```jsx
import styles from './Button.module.css'

function Button({ children, ...props }) {
  return (
    <button className={styles.button} {...props}>
      {children}
    </button>
  )
}
```

### Theming

The app supports light and dark themes using CSS custom properties. Toggle themes using the `useTheme` hook:

```jsx
import { useTheme } from '@/hooks/useTheme'

function ThemeToggle() {
  const { theme, toggleTheme } = useTheme()
  
  return (
    <button onClick={toggleTheme}>
      {theme === 'light' ? '🌙' : '☀️'}
    </button>
  )
}
```

## API Development

### Adding New Endpoints

1. Create a new router in `backend/app/api/`:

```python
# backend/app/api/items.py
from fastapi import APIRouter, Depends
from app.auth.dependencies import get_current_active_user

router = APIRouter(prefix="/items", tags=["items"])

@router.get("/")
async def get_items(current_user = Depends(get_current_active_user)):
    return {"items": []}
```

2. Include the router in `main.py`:

```python
from app.api.items import router as items_router
app.include_router(items_router, prefix="/api")
```

### Database Models

Create new models in `backend/app/models/`:

```python
# backend/app/models/item.py
from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base

class Item(Base):
    __tablename__ = "items"
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    description = Column(String)
    owner_id = Column(Integer, ForeignKey("users.id"))
    
    owner = relationship("User", back_populates="items")
```

## Testing

### Backend Tests

```bash
cd backend

# Run all tests
pytest

# Run with coverage
pytest --cov=app

# Run specific test file
pytest tests/test_auth.py
```

### Frontend Tests

```bash
cd frontend

# Run all tests
npm test

# Run with coverage
npm run test:coverage

# Run in watch mode
npm run test:watch
```

## Troubleshooting

### Common Issues

1. **Database connection errors**
   - Check if PostgreSQL is running
   - Verify DATABASE_URL is correct
   - Ensure database exists

2. **Frontend build errors**
   - Clear node_modules: `rm -rf node_modules && npm install`
   - Check Node.js version compatibility

3. **Docker issues**
   - Restart Docker daemon
   - Clear Docker cache: `docker system prune`
   - Check port conflicts

### Getting Help

- Check the [API documentation](api.md)
- Review [deployment guide](deployment.md)
- Open an issue on GitHub

## Next Steps

- [Deploy to production](deployment.md)
- [Customize authentication](api.md#authentication)
- [Add new features](../CONTRIBUTING.md)
