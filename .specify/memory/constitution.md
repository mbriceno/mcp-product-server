<!--
Sync Impact Report:
- Version change: 1.1.0 → 1.2.0
- List of modified principles:
    - 2. Technical Stack & Standards: Removed SQLModel (ORM) in favor of Psycopg 3 (Native Async) to support high-scale connection pooling.
    - 3. Development Principles: Replaced SQLModel requirements with "Native Async Persistence" and "Multi-Layer Caching" rules.
    - 4. Security & Governance: Added principles for pool governance and cache security.
- Added sections: None
- Removed sections: None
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
- **MCP Server**: Official Python `mcp` SDK with `FastMCP`.
- **Persistence**: **PostgreSQL** with native asynchronous communication using **psycopg (Version 3)** and `AsyncConnectionPool`.
- **Caching**: **Redis** for read-heavy endpoints and frequent query optimization.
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
- **Native Async Persistence**: Utilize `psycopg`'s `AsyncConnection` and `AsyncCursor` for all database interactions. Raw SQL should be parameterized to prevent injection.
- **Multi-Layer Caching**: Implement TTL-based caching for static/slow data (Categories) and an invalidation-aware strategy for volatile data (Products/Stock).
- **Search-to-Cache Optimization**: Frequently accessed search queries (Popular Queries) must be optimized via a specialized caching layer to reduce database load.

### 4. Security & Governance
- **Layered Authentication**:
    - **API Layer**: Protected by Service Tokens or OAuth2/JWT.
    - **MCP Layer**: Mandatory `X-API-Key` validation for all incoming SSE connections.
- **Input Sanitization**: Use Pydantic models for strict type validation at both the API and MCP boundaries to prevent prompt injection or malformed data processing.
- **Least Privilege**: The API service account used by the MCP server should have read-only permissions unless write tools are explicitly required.
- **Connection Governance**: Use strict pooling (`AsyncConnectionPool`) with tuned `min_size` and `max_size` to prevent DB connection exhaustion under high-scale scenarios.
- **Cache Integrity**: Ensure sensitive data is not leaked into public caching layers. All cached product data must adhere to the same visibility rules as the primary store.

### 5. Implementation Rules
- **Tool Granularity**: Design atomic, purposeful tools (e.g., `search_products`, `get_stock_levels`) to keep the AI's context window clean and efficient.
- **Documentation**: Every tool must include a clear, descriptive docstring that explains its "intent" to the AI.
- **Code Style**: Adhere to PEP 8 standards and prioritize modularity (splitting logic into services, routes, and schemas).

### 6. Core Engineering Excellence (SOLID, DRY, KISS)
- Apply SOLID, DRY, and KISS principles to all code development. 
- Variable and function names MUST be self-descriptive (Clean Code standards).
- Code should be readable, maintainable, and avoid unnecessary complexity.

## Governance
This Constitution supersedes all other project documentation and practices. All Pull Requests and design reviews MUST verify compliance with these principles.

### Versioning Policy
- **MAJOR**: Backward incompatible governance/principle removals or redefinitions.
- **MINOR**: New principle/section added or materially expanded guidance.
- **PATCH**: Clarifications, wording, typo fixes, non-semantic refinements.

### Amendment Procedure
Changes to this Constitution must be documented in the Sync Impact Report and reflected in version number updates. Significant amendments require approval from the architecture lead.

**Version**: 1.2.0 | **Ratified**: 2026-04-16 | **Last Amended**: 2026-04-17
