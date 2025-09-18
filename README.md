# Python FastAPI Starter

A comprehensive, production-ready FastAPI starter template with authentication, database integration, modern frontend, and CI/CD pipeline.

## 🚀 Features

- **FastAPI Backend** with async/await support
- **Dual Authentication System** - Mock (development) and JWT (production)
- **Neon PostgreSQL** database integration with migrations
- **Modern Frontend** with CSS Modules and theming
- **Light/Dark Mode** with mobile-first responsive design
- **CI/CD Pipeline** with GitHub Actions
- **Railway Deployment** ready configuration
- **Docker** support for local development

## 🏗️ Architecture

```
├── backend/           # FastAPI application
├── frontend/          # React frontend with CSS modules
├── database/          # Database migrations and scripts
├── deployment/        # Deployment configurations
├── docs/             # Documentation
├── scripts/          # Utility scripts
└── .github/          # CI/CD workflows
```

## 🚦 Quick Start

### Prerequisites

- Python 3.11+
- Node.js 18+
- Docker & Docker Compose
- PostgreSQL (or Neon account)

### Local Development

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd python-fast-api-starter
   ```

2. **Set up environment variables**
   ```bash
   cp .env.example .env
   # Edit .env with your configuration
   ```

3. **Start with Docker Compose**
   ```bash
   docker-compose up -d
   ```

4. **Or run manually:**
   
   **Backend:**
   ```bash
   cd backend
   pip install -r requirements.txt
   uvicorn main:app --reload
   ```
   
   **Frontend:**
   ```bash
   cd frontend
   npm install
   npm run dev
   ```

### Production Deployment

This starter is configured for Railway deployment. See [deployment documentation](docs/deployment.md) for detailed instructions.

## 📚 Documentation

- [Setup Guide](docs/setup.md)
- [API Documentation](docs/api.md)
- [Deployment Guide](docs/deployment.md)
- [Contributing](CONTRIBUTING.md)

## 🔧 Configuration

### Authentication Modes

Switch between authentication modes using the `AUTH_MODE` environment variable:

- `mock` - For development and testing
- `jwt` - For production with real user authentication

### Database

Supports both local PostgreSQL and Neon cloud database. Configure via environment variables.

### Theming

The frontend supports automatic light/dark mode detection and manual theme switching.

## 🧪 Testing

```bash
# Backend tests
cd backend && pytest

# Frontend tests
cd frontend && npm test
```

## 📦 Tech Stack

### Backend
- **FastAPI** - Modern Python web framework
- **SQLAlchemy** - Database ORM with async support
- **Alembic** - Database migrations
- **Pydantic** - Data validation
- **JWT** - Authentication tokens
- **pytest** - Testing framework

### Frontend
- **React 18** - UI library
- **Vite** - Build tool
- **CSS Modules** - Scoped styling
- **React Query** - Data fetching
- **React Router** - Navigation

### DevOps
- **Docker** - Containerization
- **GitHub Actions** - CI/CD
- **Railway** - Deployment platform
- **Nginx** - Reverse proxy

## 🤝 Contributing

Please read [CONTRIBUTING.md](CONTRIBUTING.md) for details on our code of conduct and the process for submitting pull requests.

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🆘 Support

If you have any questions or run into issues, please check the [documentation](docs/) or open an issue.
