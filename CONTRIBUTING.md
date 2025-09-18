# Contributing to FastAPI Starter

Thank you for your interest in contributing to FastAPI Starter! This document provides guidelines and information for contributors.

## 🚀 Getting Started

1. Fork the repository
2. Clone your fork: `git clone https://github.com/your-username/python-fast-api-starter.git`
3. Create a new branch: `git checkout -b feature/your-feature-name`
4. Follow the [setup guide](docs/setup.md) to get the project running locally

## 📋 Development Guidelines

### Code Style

#### Backend (Python)
- Follow PEP 8 style guidelines
- Use type hints for all function parameters and return values
- Write docstrings for all public functions and classes
- Use `black` for code formatting: `black .`
- Use `isort` for import sorting: `isort .`
- Run `flake8` for linting: `flake8 .`
- Run `mypy` for type checking: `mypy .`

#### Frontend (JavaScript/React)
- Use ESLint configuration provided in the project
- Follow React best practices and hooks guidelines
- Use CSS Modules for component styling
- Write meaningful component and variable names
- Format code with Prettier: `npm run format`

### Commit Messages

Use conventional commit format:

```
type(scope): description

[optional body]

[optional footer]
```

Types:
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation changes
- `style`: Code style changes (formatting, etc.)
- `refactor`: Code refactoring
- `test`: Adding or updating tests
- `chore`: Maintenance tasks

Examples:
```
feat(auth): add OAuth2 Google integration
fix(api): resolve user registration validation error
docs(setup): update Docker installation instructions
```

### Testing

#### Backend Tests
- Write tests for all new features and bug fixes
- Maintain test coverage above 80%
- Use pytest for testing
- Place tests in `backend/tests/`
- Run tests: `pytest`

#### Frontend Tests
- Write unit tests for components and utilities
- Use React Testing Library for component tests
- Place tests in `frontend/src/__tests__/`
- Run tests: `npm test`

### Database Changes

When making database schema changes:

1. Create Alembic migrations:
   ```bash
   cd backend
   alembic revision --autogenerate -m "Description of changes"
   ```

2. Review the generated migration file
3. Test the migration:
   ```bash
   alembic upgrade head
   alembic downgrade -1
   alembic upgrade head
   ```

## 🔧 Project Structure

```
├── backend/                 # FastAPI backend
│   ├── app/
│   │   ├── api/            # API routes
│   │   ├── auth/           # Authentication logic
│   │   ├── core/           # Core configuration
│   │   ├── models/         # Database models
│   │   └── tests/          # Backend tests
│   ├── main.py             # FastAPI app entry point
│   └── requirements.txt    # Python dependencies
├── frontend/               # React frontend
│   ├── src/
│   │   ├── components/     # React components
│   │   ├── hooks/          # Custom hooks
│   │   ├── styles/         # CSS modules and global styles
│   │   ├── utils/          # Utility functions
│   │   └── __tests__/      # Frontend tests
│   └── package.json        # Node.js dependencies
├── database/               # Database scripts and migrations
├── deployment/             # Deployment configurations
├── docs/                   # Documentation
└── .github/                # GitHub Actions workflows
```

## 🐛 Bug Reports

When reporting bugs, please include:

1. **Description**: Clear description of the issue
2. **Steps to reproduce**: Detailed steps to reproduce the bug
3. **Expected behavior**: What you expected to happen
4. **Actual behavior**: What actually happened
5. **Environment**: OS, Python version, Node.js version, browser
6. **Screenshots**: If applicable
7. **Logs**: Relevant error messages or logs

Use the bug report template when creating issues.

## 💡 Feature Requests

When requesting features:

1. **Use case**: Describe the problem you're trying to solve
2. **Proposed solution**: Your idea for solving it
3. **Alternatives**: Other solutions you've considered
4. **Additional context**: Any other relevant information

## 🔄 Pull Request Process

1. **Create an issue** first to discuss the change (for significant changes)
2. **Fork and branch**: Create a feature branch from `main`
3. **Implement**: Make your changes following the guidelines above
4. **Test**: Ensure all tests pass and add new tests if needed
5. **Document**: Update documentation if necessary
6. **Commit**: Use conventional commit messages
7. **Push**: Push your branch to your fork
8. **Pull Request**: Create a PR with a clear title and description

### PR Requirements

- [ ] All tests pass
- [ ] Code follows style guidelines
- [ ] Documentation is updated (if applicable)
- [ ] Commit messages follow conventional format
- [ ] No merge conflicts with main branch
- [ ] PR description explains the changes

### PR Review Process

1. Automated checks must pass (CI/CD pipeline)
2. At least one maintainer review is required
3. Address any feedback from reviewers
4. Once approved, a maintainer will merge the PR

## 🏗️ Architecture Decisions

### Authentication System

The dual authentication system (mock/JWT) is designed to:
- Enable rapid frontend development without database setup
- Provide production-ready authentication for deployment
- Allow easy switching between modes via environment variables

### CSS Modules vs Tailwind

We chose CSS Modules over Tailwind because:
- Better component encapsulation
- More explicit styling approach
- Easier theme customization with CSS custom properties
- Smaller bundle size for this use case

### Database Choice

We use PostgreSQL with Neon because:
- Excellent async support with SQLAlchemy
- JSON/JSONB support for flexible data
- Strong ecosystem and tooling
- Neon provides serverless PostgreSQL with great developer experience

## 🚦 Release Process

1. **Version bump**: Update version in relevant files
2. **Changelog**: Update CHANGELOG.md with new features and fixes
3. **Tag**: Create a git tag with the version number
4. **Release**: Create a GitHub release with release notes
5. **Deploy**: Automated deployment to staging/production

## 📞 Getting Help

- **Documentation**: Check the [docs/](docs/) directory
- **Issues**: Search existing issues before creating new ones
- **Discussions**: Use GitHub Discussions for questions
- **Discord**: Join our community Discord (link in README)

## 🙏 Recognition

Contributors will be recognized in:
- README.md contributors section
- Release notes for significant contributions
- Annual contributor appreciation posts

## 📄 License

By contributing, you agree that your contributions will be licensed under the same license as the project (MIT License).

---

Thank you for contributing to FastAPI Starter! 🎉
