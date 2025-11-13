# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Planned
- Persistent session storage (database integration)
- Authentication and authorization system
- Rate limiting middleware
- Comprehensive test suite
- CI/CD pipeline

## [0.1.0] - 2024-11-13

### Added
- Initial release of ChatKit Demo API
- FastAPI-based RESTful API implementation
- Session management endpoints (create, list, retrieve, delete)
- Chat completion endpoint with streaming support
- OpenAI ChatKit API integration
- Docker containerization with multi-stage builds
- Docker Compose configuration for easy deployment
- Health check endpoints
- Auto-generated API documentation (Swagger/ReDoc)
- Environment-based configuration management
- Modern Python tooling (uv, ruff)
- Code quality enforcement (linting and formatting)
- Comprehensive README documentation
- Example usage script
- Production deployment checklist
- CORS middleware configuration
- Pydantic models for request/response validation
- In-memory session storage
- Semantic versioning guidelines
- MIT License

### Technical Details
- Python 3.11+ support
- FastAPI framework for async API development
- OpenAI Python SDK integration
- Type hints throughout codebase
- Modern union syntax for type annotations (PEP 604)
- Non-root Docker user for security
- Health check implementation for container orchestration

### Developer Experience
- uv package manager integration
- ruff for linting and formatting
- Makefile for common operations
- Development and production environment separation
- Interactive API documentation
- Example scripts for testing

## Version Format

Versions follow the MAJOR.MINOR.PATCH format:
- MAJOR: Incompatible API changes
- MINOR: Backwards-compatible functionality additions
- PATCH: Backwards-compatible bug fixes

Pre-release versions may include additional labels (e.g., 0.1.0-alpha, 0.1.0-beta, 0.1.0-rc.1)

[Unreleased]: https://github.com/gendonholaholo/chatkit-demo/compare/v0.1.0...HEAD
[0.1.0]: https://github.com/gendonholaholo/chatkit-demo/releases/tag/v0.1.0
