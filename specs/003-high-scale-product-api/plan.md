# Implementation Plan: Phase 1: High-Scale Product REST API

**Branch**: `003-high-scale-product-api` | **Date**: 2026-04-17 | **Spec**: [specs/003-high-scale-product-api/spec.md](spec.md)
**Input**: High-scale product ecosystem Phase 1 requirements focusing on FastAPI, PostgreSQL (psycopg3), and Redis caching.

## Summary

This feature implements the foundational REST API for the product ecosystem. The design prioritizes high-scale read operations through a multi-layered caching strategy using Redis (including a "Search-to-Cache" mechanism for popular queries) and efficient database connection management via `psycopg`'s `AsyncConnectionPool`.

## Technical Context

**Language/Version**: Python 3.11+  
**Primary Dependencies**: FastAPI, Pydantic v2, psycopg[pool], redis (redis-py), uvicorn  
**Storage**: PostgreSQL (Primary Persistence), Redis (Caching Layer)  
**Testing**: [None - Phase 1 No-Test Policy per Constitution]  
**Target Platform**: Linux / Containerized  
**Project Type**: Web Service (REST API)  
**Performance Goals**: 500+ concurrent read req/s; <100ms latency for cached categories; <200ms for popular searches.  
**Constraints**: <1s stock update visibility; asynchronous non-blocking I/O throughout.  
**Scale/Scope**: Category and Product management with extensible metadata.

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

| Principle | Compliance | Notes |
|-----------|------------|-------|
| **API-First & Cache-Centric** | ✅ Pass | Core focus of this phase. |
| **FastAPI / Python 3.11+** | ✅ Pass | Specified as the framework. |
| **PostgreSQL / psycopg v3** | ✅ Pass | Using AsyncConnectionPool. |
| **Strict Asynchronicity** | ✅ Pass | Mandatory use of async/await for all I/O. |
| **No-Test Policy (Phase 1)** | ✅ Pass | No tests will be generated in this phase. |
| **Contract-First** | ✅ Pass | Pydantic v2 models will define the schema first. |
| **Independent Deliverability** | ✅ Pass | API is stand-alone and testable via HTTP clients. |

## Project Structure

### Source Code (repository root)

```text
src/
├── api/
│   ├── routes/
│   │   ├── categories.py    # GET /categories
│   │   └── products.py      # GET /products, GET /products/{id}
│   ├── schemas/
│   │   ├── category.py      # Pydantic v2 models
│   │   └── product.py       # Pydantic v2 models
│   └── dependencies.py      # Auth, Pagination
├── core/
│   ├── config.py            # Settings/Env management
│   ├── database.py          # AsyncConnectionPool management
│   └── cache.py             # Redis connection and logic
├── services/
│   ├── product_service.py   # Business logic & Cache coordination
│   └── category_service.py  # Business logic & Cache coordination
├── models/
│   └── domain.py            # Internal domain representations
└── main.py                  # FastAPI entry point
```

**Structure Decision**: Service-based architecture to separate routing logic from business/data logic, as requested.

## Research & Decisions (Phase 0)

| Decision | Rationale |
|----------|-----------|
| **Search-to-Cache Logic** | **Frequency-based (Top N)**: Use Redis `ZINCRBY` to track query frequency; cache top N queries to optimize popular searches. |
| **Filtering Strategy** | **Extended**: Support Category, Price range, Stock status, and SKU filters. |
| **Cache Invalidation** | **Change-on-Write**: Clear/Update Redis entries immediately on stock updates or category changes to ensure SC-004 compliance (<1s stale data). |
| **Connection Pooling** | **psycopg.AsyncConnectionPool**: Built-in high-performance pool for Postgres 14+. |

## Data Model (Phase 1)

### Entities

- **Category**
  - `id`: UUID (Primary Key)
  - `name`: String (Unique, Indexed)
  - `description`: Text
- **Product**
  - `id`: UUID (Primary Key)
  - `category_id`: UUID (Foreign Key)
  - `name`: String (Indexed)
  - `sku`: String (Unique, Indexed)
  - `price`: Decimal
  - `stock`: Integer
  - `metadata`: JSONB (Flexible attributes)

## Contract Definition

### Endpoints

- `GET /categories`: Returns all categories. Cached for 1 hour or until change.
- `GET /products`: Search/Filter products.
  - Query Params: `q`, `category_id`, `min_price`, `max_price`, `in_stock`.
  - Popular queries cached in Redis.
- `GET /products/{id}`: Individual product view. Cached until stock changes.
