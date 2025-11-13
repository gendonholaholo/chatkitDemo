# ChatKit Demo API

A production-ready demonstration application showcasing OpenAI ChatKit API integration using FastAPI and modern Python development practices.

## Overview

This application provides a RESTful API for managing chat sessions and interacting with OpenAI's ChatKit API. It demonstrates session management, streaming responses, and production-grade containerization.

## Features

- Session Management: Create, list, retrieve, and delete chat sessions
- Chat Completions: Support for both streaming and non-streaming responses
- OpenAI Integration: Full integration with OpenAI Chat Completions API
- Production Ready: Docker containerization with health checks
- Modern Stack: FastAPI, Python 3.11+, uv package manager, ruff linter
- API Documentation: Auto-generated OpenAPI/Swagger documentation

## Technical Stack

- Backend: Python 3.11+ with FastAPI
- Package Manager: uv
- Code Quality: ruff (linter and formatter)
- Containerization: Docker and Docker Compose
- AI Integration: OpenAI ChatKit/Chat Completions API

## Prerequisites

- Python 3.11 or higher
- Docker and Docker Compose (for containerized deployment)
- OpenAI API key

## Installation

### Docker Deployment (Recommended)

1. Clone the repository and navigate to the project directory

2. Create environment configuration:
   ```bash
   cp .env.example .env
   ```

3. Edit `.env` and configure your OpenAI API key:
   ```bash
   OPENAI_API_KEY=sk-your-actual-api-key-here
   ```

4. Build and start the application:
   ```bash
   docker compose up --build
   ```

5. Access the application:
   - API Base URL: http://localhost:8000
   - API Documentation: http://localhost:8000/docs
   - Health Check: http://localhost:8000/api/v1/health

### Local Development

#### Using uv (Recommended)

1. Install uv package manager:
   ```bash
   curl -LsSf https://astral.sh/uv/install.sh | sh
   ```

2. Sync dependencies:
   ```bash
   uv sync --dev
   ```

3. Configure environment:
   ```bash
   cp .env.example .env
   # Edit .env and add your OPENAI_API_KEY
   ```

4. Run the application:
   ```bash
   uv run uvicorn app.main:app --reload
   ```

#### Traditional Virtual Environment

1. Create and activate virtual environment:
   ```bash
   uv venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   uv pip install -e ".[dev]"
   ```

2. Configure environment variables:
   ```bash
   cp .env.example .env
   # Edit .env and add your OPENAI_API_KEY
   ```

3. Run the application:
   ```bash
   uvicorn app.main:app --reload
   ```

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/v1/` | Root endpoint with application info |
| GET | `/api/v1/health` | Health check endpoint |
| POST | `/api/v1/sessions` | Create a new chat session |
| GET | `/api/v1/sessions` | List all sessions |
| GET | `/api/v1/sessions/{session_id}` | Retrieve session details |
| DELETE | `/api/v1/sessions/{session_id}` | Delete a session |
| POST | `/api/v1/chat` | Chat endpoint (supports sessions and streaming) |

## Usage Examples

### Health Check

```bash
curl http://localhost:8000/api/v1/health
```

### Create Chat Session

```bash
curl -X POST http://localhost:8000/api/v1/sessions \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Technical Discussion",
    "system_prompt": "You are a helpful AI assistant."
  }'
```

### Send Chat Message

```bash
curl -X POST http://localhost:8000/api/v1/chat \
  -H "Content-Type: application/json" \
  -d '{
    "session_id": "your-session-id",
    "messages": [
      {"role": "user", "content": "Explain FastAPI"}
    ],
    "stream": false
  }'
```

### Streaming Chat Response

```bash
curl -X POST http://localhost:8000/api/v1/chat \
  -H "Content-Type: application/json" \
  -d '{
    "session_id": "your-session-id",
    "messages": [
      {"role": "user", "content": "Tell me about Python"}
    ],
    "stream": true
  }'
```

## Project Structure

```
chatkit/
├── app/                  # Application source code
│   ├── __init__.py
│   ├── main.py          # FastAPI application entry point
│   ├── config.py        # Configuration management
│   ├── models.py        # Pydantic data models
│   ├── api/
│   │   └── routes.py    # API endpoint definitions
│   └── services/
│       └── chatkit.py   # ChatKit service implementation
├── tests/               # Test suite
├── .env.example         # Environment variable template
├── Dockerfile          # Docker container definition
├── docker-compose.yml  # Docker Compose configuration
├── pyproject.toml      # Python project metadata
├── Makefile            # Build automation
└── README.md           # Project documentation
```

## Configuration

Environment variables (configured in `.env` file):

| Variable | Description | Default |
|----------|-------------|---------|
| `OPENAI_API_KEY` | OpenAI API key | Required |
| `OPENAI_MODEL` | OpenAI model identifier | `gpt-4o-mini` |
| `OPENAI_MAX_TOKENS` | Maximum tokens per response | `1000` |
| `OPENAI_TEMPERATURE` | Model temperature setting | `0.7` |
| `PORT` | Application server port | `8000` |
| `HOST` | Application server host | `0.0.0.0` |
| `ENVIRONMENT` | Environment mode | `development` |

## Development

### Code Quality

Format code:
```bash
ruff format .
```

Lint code:
```bash
ruff check .
```

Auto-fix linting issues:
```bash
ruff check --fix .
```

### Testing

Run test suite:
```bash
uv run pytest
```

Run example usage script:
```bash
uv run python example_usage.py
```

### Dependency Management

Add runtime dependency:
```bash
uv add <package-name>
```

Add development dependency:
```bash
uv add --dev <package-name>
```

## Docker Operations

Build image:
```bash
docker compose build
```

Start service in background:
```bash
docker compose up -d
```

View logs:
```bash
docker compose logs -f
```

Stop service:
```bash
docker compose down
```

## Versioning

This project follows [Semantic Versioning](https://semver.org/) (SemVer):

- MAJOR version for incompatible API changes
- MINOR version for backwards-compatible functionality additions
- PATCH version for backwards-compatible bug fixes

Current version: 0.1.0

### Creating a Release

1. Update version in `pyproject.toml`
2. Update `CHANGELOG.md` with release notes
3. Commit changes:
   ```bash
   git add pyproject.toml CHANGELOG.md
   git commit -m "chore: bump version to X.Y.Z"
   ```
4. Create and push tag:
   ```bash
   git tag -a vX.Y.Z -m "Release version X.Y.Z"
   git push origin main --tags
   ```

### Version History

See [CHANGELOG.md](CHANGELOG.md) for detailed version history.

## Production Deployment

Pre-deployment checklist:

- [ ] Set `ENVIRONMENT=production` in environment configuration
- [ ] Use secure, unique `OPENAI_API_KEY`
- [ ] Configure CORS allowed origins in `app/main.py`
- [ ] Set up reverse proxy (nginx/Caddy) with SSL/TLS
- [ ] Configure logging and monitoring infrastructure
- [ ] Implement persistent session storage (currently in-memory)
- [ ] Add rate limiting middleware
- [ ] Implement authentication and authorization
- [ ] Set up automated backups
- [ ] Configure health check endpoints for load balancer

## API Documentation

Interactive API documentation is available when the application is running:

- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

These interfaces provide complete API specifications and allow direct endpoint testing from the browser.

## Contributing

Contributions are welcome. Please ensure all code changes:

- Pass linting checks (`ruff check .`)
- Follow the existing code style (`ruff format .`)
- Include appropriate tests
- Update documentation as needed

## License

This project is licensed under the MIT License.

## Author

Developed by [gendonholaholo](https://github.com/gendonholaholo)

## Acknowledgments

Built with FastAPI, OpenAI ChatKit API, and modern Python tooling.
