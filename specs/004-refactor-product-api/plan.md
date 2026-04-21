# Implementation Plan: Refactor Product API to SQLModel

**Branch**: `004-refactor-product-api` | **Date**: 2026-04-17 | **Spec**: [specs/004-refactor-product-api/spec.md](spec.md)
**Input**: Feature specification for refactoring the existing REST API to a Service-Repository pattern using SQLModel and Docker.

## Summary

This plan refactors the existing Phase 1 API from raw SQL/Psycopg to a structured, type-safe architecture using SQLModel (SQLAlchemy 2.0 + Pydantic v2). It introduces a Repository layer for data access (with cache-aside logic) and a Service layer for business orchestration. The entire stack will be containerized using Docker Compose.

## Technical Context

**Language/Version**: Python 3.11+  
**Primary Dependencies**: FastAPI, SQLModel, sqlalchemy.ext.asyncio, redis (async), uvicorn  
**Storage**: PostgreSQL (DB), Redis (Cache)  
**Testing**: [None - No Testing policy for this iteration]  
**Target Platform**: Linux (Docker)  
**Project Type**: Web Service  
**Performance Goals**: <100ms for cached reads, high-concurrency pooling via SQLAlchemy AsyncSession.  
**Constraints**: Zero raw SQL. Strict layer separation (Models, Repositories, Services, API). Keyset pagination.  
**Scale/Scope**: Category and Product entities with JSONB metadata.

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

| Principle | Compliance | Notes |
|-----------|------------|-------|
| **API-First & Cache-Centric** | ✅ Pass | Using Redis cache-aside in Repository layer. |
| **SQLModel / Pydantic v2** | ✅ Pass | Central to this refactor. |
| **Service-Repository Pattern** | ✅ Pass | Explicitly requested. |
| **Strict Asynchronicity** | ✅ Pass | Using `AsyncSession` and `asyncio` Redis. |
| **Docker-Ready** | ✅ Pass | Dockerfile and docker-compose.yml included. |
| **No Raw SQL** | ✅ Pass | All queries will use SQLModel expressions. |

## Project Structure

### Documentation (this feature)

```text
specs/004-refactor-product-api/
├── plan.md              # This file
├── research.md          # Phase 0 output
├── data-model.md        # Phase 1 output
├── quickstart.md        # Phase 1 output
└── checklists/
    └── requirements.md
```

### Source Code (repository root)

```text
src/
├── api/
│   └── v1/
│       ├── routes/
│       │   ├── categories.py
│       │   └── products.py
│       └── dependencies.py   # DI for Services/Repos
├── models/
│   ├── category.py           # SQLModel Category
│   └── product.py            # SQLModel Product
├── repositories/
│   ├── base.py               # Base repo with cache-aside logic
│   ├── category_repo.py
│   └── product_repo.py
├── services/
│   ├── category_service.py
│   └── product_service.py
├── core/
│   ├── config.py             # Settings
│   ├── database.py           # SQLModel AsyncEngine/Session
│   └── cache.py              # Redis client
└── main.py                   # FastAPI init

docker/
├── Dockerfile
└── .dockerignore
docker-compose.yml
.env.example
```

**Structure Decision**: Option 1 (Single project) with the requested modular layout.

## Complexity Tracking

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| None | N/A | N/A |
