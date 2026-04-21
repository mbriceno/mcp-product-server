<!--
Sync Impact Report:
- Version change: 1.2.0 → 1.3.0
- List of modified principles:
- Added sections: None
- Removed sections: Infrastructure & Deployment (moved to principle 2/4)
- Templates requiring updates:
    - .specify/templates/plan-template.md: ✅ updated
    - .specify/templates/spec-template.md: ✅ updated
    - .specify/templates/tasks-template.md: ✅ updated
- Follow-up TODOs: None
-->

# MCP Product Ecosystem - Constitution

## Core Principles

## 1. Project Core Identity
- **Goal**: Develop a scalable, enterprise-grade ecosystem to expose product data to AI models.
- **Architecture**: **API-First & Cache-Centric**. A decoupled design where a REST API manages business logic and data persistence, optimized for high-volume read operations.
- **Workflow**: `Postgres (DB) <-> Redis (Cache) <-> FastAPI (API) <-> MCP Server (SSE) <-> AI Client`.

### 2. Technical Stack & Standards
- **Backend API**: Python 3.11+ using **FastAPI** for high-performance asynchronous operations.
- **ORM**: **SQLModel** (which integrates SQLAlchemy 2.0 + Pydantic v2).
- **MCP Server**: Official Python `mcp` SDK with `FastMCP`.
- **Database**: PostgreSQL with **Async Connection Pooling** using `sqlalchemy.ext.asyncio`.
- **Caching**: **Redis** for read-aside caching strategy.
- **Communication**:
    - **Internal**: MCP-to-API calls must use `httpx` (Asynchronous HTTP Client).
    - **External**: MCP Server must use **SSE (Server-Sent Events)** for remote transport.

### 3. Development Principles (The "Leyes")
- **Separation of Concerns**: 
    - The **REST API** handles business logic, data validation, and database integrity.
    - The **MCP Server** handles tool definition, semantic mapping, and AI context optimization.
- **No Direct SQL in MCP**: Under no circumstances shall the MCP Server perform direct SQL queries. It must consume the REST API endpoints.
- **Contract-First Development**: API schemas (OpenAPI/Pydantic) must be defined before implementing corresponding MCP tools.
- **Strict Asynchronicity**: All network I/O (Database, API calls, SSE streams) must be non-blocking using `async/await`.
- **Iterative Phase 1 (No-Test Policy)**: Focus on architectural integrity and functional implementation. Do not generate unit or integration tests in this phase.
- **Independent Deliverability**: Features and user stories must be designed and implemented such that they are independently testable and deliverable increments.
- **Unified Modeling**: Use **SQLModel** classes to define both database tables and Pydantic schemas. Avoid redundant model definitions.
- **No Raw SQL**: All database interactions must use the SQLModel/SQLAlchemy `select`, `insert`, `update` expressions. Raw SQL strings are prohibited.
- **Dependency Injection**: Database sessions (`AsyncSession`) must be managed via FastAPI dependencies.
- **Separation of Concerns**: Keep business logic in `services/`, database models in `models/`, and routes in `api/`.
- **Multi-Layer Caching**: Implement TTL-based caching for static/slow data (Categories) and an invalidation-aware strategy for volatile data (Products/Stock).
- **Search-to-Cache Optimization**: Frequently accessed search queries (Popular Queries) must be optimized via a specialized caching layer to reduce database load.

### 4. Security & Governance
- **Layered Authentication**:
    - **API Layer**: Protected by Service Tokens or OAuth2/JWT.
    - **MCP Layer**: Mandatory `X-API-Key` validation for all incoming SSE connections.
- **Input Sanitization**: Use Pydantic models for strict type validation at both the API and MCP boundaries to prevent prompt injection or malformed data processing.
- **Least Privilege**: The API service account used by the MCP server should have read-only permissions unless write tools are explicitly required.
- **Cache Integrity**: Ensure sensitive data is not leaked into public caching layers. All cached product data must adhere to the same visibility rules as the primary store.
- **Connection Management**: Ensure the `AsyncEngine` and `AsyncSession` are configured with a robust pool size for high concurrency.
- **Serialization**: Use SQLModel's `.model_dump()` and `.model_validate()` for clean JSON conversion between the DB, Cache, and API layers.

### 5. Implementation Rules
- **Tool Granularity**: Design atomic, purposeful tools (e.g., `search_products`, `get_stock_levels`) to keep the AI's context window clean and efficient.
- **Documentation**: Every tool must include a clear, descriptive docstring that explains its "intent" to the AI.
- **Code Style**: Adhere to PEP 8 standards and prioritize modularity (splitting logic into services, routes, and schemas).

### 6. Core Engineering Excellence (SOLID, DRY, KISS)
- Apply SOLID, DRY, and KISS principles to all code development. 
- Variable and function names MUST be self-descriptive (Clean Code standards).
- Code should be readable, maintainable, and avoid unnecessary complexity.
- Separate business logic into Services and Repositories. This ensures a decoupled, testable, and maintainable codebase.
- Always generate code for Python that MUST follow Ruff linter and formatter rules.

## Infrastructure & Deployment
- The project MUST be "Docker-ready" at all times. A `docker-compose.yml` MUST be maintained for local development, including services for PostgreSQL, Redis, MCP server and client. 
- All infrastructure components should be easily reproducible across environments.

## Governance
This Constitution supersedes all other project documentation and practices. All Pull Requests and design reviews MUST verify compliance with these principles.

### Versioning Policy
- **MAJOR**: Backward incompatible governance/principle removals or redefinitions.
- **MINOR**: New principle/section added or materially expanded guidance.
- **PATCH**: Clarifications, wording, typo fixes, non-semantic refinements.

### Amendment Procedure
Changes to this Constitution must be documented in the Sync Impact Report and reflected in version number updates. Significant amendments require approval from the architecture lead.

**Version**: 1.3.0 | **Ratified**: 2026-04-16 | **Last Amended**: 2026-04-17
