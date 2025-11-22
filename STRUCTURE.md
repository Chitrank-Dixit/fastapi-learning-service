# FastAPI Learning Service - Complete Project

A production-ready FastAPI CRUD service with OAuth2 authentication, PostgreSQL, and comprehensive testing.

## ðŸ“ Project Structure

```
fastapi-learning-service/
â”œâ”€â”€ app/
â”‚   â”œâ”€â”€ __init__.py
â”‚   â”œâ”€â”€ main.py                    # Application entry point
â”‚   â”œâ”€â”€ database.py                # Database session management
â”‚   â”œâ”€â”€ models/                    # SQLAlchemy models
â”‚   â”‚   â”œâ”€â”€ __init__.py
â”‚   â”‚   â”œâ”€â”€ user.py
â”‚   â”‚   â””â”€â”€ item.py
â”‚   â”œâ”€â”€ schemas/                   # Pydantic schemas
â”‚   â”‚   â”œâ”€â”€ __init__.py
â”‚   â”‚   â”œâ”€â”€ user.py
â”‚   â”‚   â”œâ”€â”€ item.py
â”‚   â”‚   â””â”€â”€ token.py
â”‚   â”œâ”€â”€ api/                       # API routes
â”‚   â”‚   â”œâ”€â”€ __init__.py
â”‚   â”‚   â”œâ”€â”€ deps.py              # Dependencies
â”‚   â”‚   â””â”€â”€ v1/
â”‚   â”‚       â”œâ”€â”€ __init__.py
â”‚   â”‚       â”œâ”€â”€ auth.py          # Authentication endpoints
â”‚   â”‚       â”œâ”€â”€ users.py         # User CRUD
â”‚   â”‚       â””â”€â”€ items.py         # Item CRUD
â”‚   â”œâ”€â”€ core/                      # Core functionality
â”‚   â”‚   â”œâ”€â”€ __init__.py
â”‚   â”‚   â”œâ”€â”€ security.py          # Password hashing, JWT
â”‚   â”‚   â””â”€â”€ config.py            # Configuration
â”‚   â””â”€â”€ tests/                     # Tests
â”‚       â”œâ”€â”€ conftest.py
â”‚       â”œâ”€â”€ unit/
â”‚       â”œâ”€â”€ functional/
â”‚       â””â”€â”€ integration/
â”œâ”€â”€ alembic/                       # Database migrations
â”œâ”€â”€ docker-compose.yml
â”œâ”€â”€ Dockerfile
â”œâ”€â”€ Makefile                       # Development commands
â”œâ”€â”€ pyproject.toml                 # Project dependencies (uv)
â””â”€â”€ README.md
```

## ðŸš€ Quick Start

### Prerequisites
- Python 3.11+
- Docker & Docker Compose
- uv (optional for local development)

### 1. Clone and Setup

```bash
# Install uv if not already installed
curl -LsSf https://astral.sh/uv/install.sh | sh

# Clone the repository (or create project directory)
mkdir fastapi-learning-service
cd fastapi-learning-service

# Copy environment variables
cp .env.example .env
# Edit .env with your settings
```

### 2. Development with Docker

```bash
# Start all services (API + PostgreSQL)
make docker-up

# View logs
make docker-logs

# Run migrations
make migrate

# Access API at http://localhost:8000
# Access API docs at http://localhost:8000/docs
```

### 3. Local Development (without Docker)

```bash
# Install dependencies
make install

# Start PostgreSQL in Docker
docker-compose up -d db

# Run migrations
make migrate

# Start development server
make dev

# Run tests
make test
```

## ðŸ“‹ Makefile Commands

### Setup & Installation
```bash
make install          # Install all dependencies using uv
make install-dev      # Install dev dependencies
```

### Development
```bash
make dev              # Start development server with auto-reload
make format           # Format code with ruff
make lint             # Lint code with ruff
make type-check       # Type check with mypy
```

### Database
```bash
make migrate          # Run database migrations
make migration MSG="message"  # Create new migration
make db-upgrade       # Upgrade database
make db-downgrade     # Downgrade database
make db-reset         # Reset database (drop + create + migrate)
```

### Testing
```bash
make test             # Run all tests
make test-unit        # Run unit tests only
make test-functional  # Run functional tests only
make test-integration # Run integration tests only
make test-cov         # Run tests with coverage report
make test-watch       # Run tests in watch mode
```

### Docker
```bash
make docker-build     # Build Docker image
make docker-up        # Start all services
make docker-down      # Stop all services
make docker-logs      # View logs
make docker-shell     # Open shell in API container
make docker-clean     # Remove all containers and volumes
```

### Other
```bash
make clean            # Clean temporary files
make help             # Show all available commands
```

## ðŸ” Authentication & Authorization

### OAuth2 with JWT Tokens

The service implements OAuth2 password flow with JWT tokens:

1. **Register**: POST `/api/v1/auth/register`
2. **Login**: POST `/api/v1/auth/login` (returns access token)
3. **Use Token**: Add header `Authorization: Bearer <token>`

### Social Authentication (Ready to Configure)

The service is structured to easily add social authentication providers:
- Google OAuth2
- GitHub OAuth2
- Facebook OAuth2

Configure in `.env`:
```
GOOGLE_CLIENT_ID=your-google-client-id
GOOGLE_CLIENT_SECRET=your-google-client-secret
```

## ðŸ“Š API Endpoints

### Authentication
- `POST /api/v1/auth/register` - Register new user
- `POST /api/v1/auth/login` - Login and get access token
- `GET /api/v1/auth/me` - Get current user info

### Users (Protected)
- `GET /api/v1/users/` - List users (admin only)
- `GET /api/v1/users/{user_id}` - Get user by ID
- `PUT /api/v1/users/{user_id}` - Update user
- `DELETE /api/v1/users/{user_id}` - Delete user

### Items (CRUD Example)
- `POST /api/v1/items/` - Create item (authenticated)
- `GET /api/v1/items/` - List items (public)
- `GET /api/v1/items/{item_id}` - Get item
- `PUT /api/v1/items/{item_id}` - Update item (owner only)
- `DELETE /api/v1/items/{item_id}` - Delete item (owner only)

## ðŸ§ª Testing Strategy

### Unit Tests
- Test individual functions and methods
- Mock external dependencies
- Fast execution

### Functional Tests
- Test API endpoints
- Use TestClient
- Test authentication flows

### Integration Tests
- Test complete workflows
- Real database (test container)
- End-to-end scenarios

## ðŸ—ï¸ Architecture Decisions

### Why These Technologies?

1. **FastAPI**: Modern, fast, type-safe framework
2. **SQLAlchemy 2.0 Async**: Best-in-class ORM with async support
3. **asyncpg**: Fastest PostgreSQL driver for Python
4. **uv**: 10-15x faster than pip, with lock files
5. **Alembic**: Industry-standard migrations
6. **pytest**: Most popular Python testing framework
7. **Docker Multi-stage**: Smaller images, faster builds

### Project Patterns

- **Repository Pattern**: Clean data access layer
- **Dependency Injection**: FastAPI's Depends() for clean code
- **Schema Validation**: Pydantic for type-safe APIs
- **Environment Config**: 12-factor app principles
- **Async All the Way**: Non-blocking I/O throughout

## ðŸ“ Environment Variables

```bash
# Application
APP_NAME=FastAPI Learning Service
API_V1_PREFIX=/api/v1
DEBUG=True
ENVIRONMENT=development

# Database
POSTGRES_USER=postgres
POSTGRES_PASSWORD=postgres
POSTGRES_DB=fastapi_learning
POSTGRES_HOST=localhost
POSTGRES_PORT=5432
DATABASE_URL=postgresql+asyncpg://postgres:postgres@localhost:5432/fastapi_learning

# Security
SECRET_KEY=your-secret-key-change-in-production
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# OAuth (Optional)
GOOGLE_CLIENT_ID=
GOOGLE_CLIENT_SECRET=
GITHUB_CLIENT_ID=
GITHUB_CLIENT_SECRET=
```

## ðŸ”§ Configuration

The app uses a layered configuration approach:

1. **Default values** in `app/core/config.py`
2. **Environment variables** from `.env` file
3. **Runtime overrides** for testing

## ðŸ“¦ Dependencies (pyproject.toml)

### Production
- fastapi[standard]
- uvicorn[standard]
- sqlalchemy[asyncio]
- asyncpg
- alembic
- python-jose[cryptography]
- passlib[bcrypt]
- python-multipart
- pydantic-settings

### Development
- pytest
- pytest-asyncio
- pytest-cov
- httpx
- ruff
- mypy

## ðŸ³ Docker Details

### Multi-stage Build
1. **Builder stage**: Install dependencies with uv
2. **Runtime stage**: Copy only necessary files
3. **Result**: ~200MB final image (vs 1GB+ without multi-stage)

### Docker Compose Services
- **db**: PostgreSQL 16 with persistent volume
- **api**: FastAPI application
- **Network**: Internal network for service communication

## ðŸ”’ Security Best Practices

1. âœ… Password hashing with bcrypt
2. âœ… JWT tokens with expiration
3. âœ… CORS configuration
4. âœ… Rate limiting ready (add redis)
5. âœ… SQL injection protection (SQLAlchemy)
6. âœ… Input validation (Pydantic)
7. âœ… Secrets from environment variables
8. âœ… HTTPS ready (add reverse proxy)

## ðŸ“ˆ Performance

- **Async all the way**: Non-blocking database operations
- **Connection pooling**: SQLAlchemy async engine
- **Fast serialization**: Pydantic v2
- **Minimal Docker image**: Multi-stage build
- **uvicorn**: High-performance ASGI server

## ðŸŽ“ Learning Resources

This project demonstrates:
- REST API design
- Authentication & authorization
- Database operations (CRUD)
- Testing strategies
- Docker containerization
- CI/CD ready structure
- Production best practices

## ðŸš¢ Deployment

### Production Checklist
- [ ] Change SECRET_KEY
- [ ] Set DEBUG=False
- [ ] Configure CORS origins
- [ ] Set up HTTPS (nginx/traefik)
- [ ] Configure logging
- [ ] Set up monitoring (Sentry)
- [ ] Database backups
- [ ] Environment-specific configs

### Deployment Options
- **Railway**: `railway up`
- **Render**: Use Dockerfile
- **AWS ECS**: Use docker-compose
- **Kubernetes**: Add k8s manifests
- **DigitalOcean**: App Platform

## ðŸ¤ Contributing

1. Fork the repository
2. Create feature branch
3. Write tests
4. Run `make test` and `make lint`
5. Submit pull request

## ðŸ“„ License

MIT License - Feel free to use for learning and production!

---

**Built with â¤ï¸ for learning FastAPI best practices in 2025**