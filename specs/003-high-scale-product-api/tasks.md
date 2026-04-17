# Tasks: Phase 1: High-Scale Product REST API

**Input**: Design documents from `/specs/003-high-scale-product-api/`
**Prerequisites**: plan.md (required), spec.md (required for user stories)

**Tests**: No-Test Policy active for Phase 1 per Constitution.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Create project directory structure in `src/` per implementation plan
- [X] T002 Initialize Python project with `requirements.txt` containing FastAPI, psycopg[pool], redis, pydantic-settings
- [X] T003 [P] Configure `.env` and `src/core/config.py` for DB and Redis connectivity

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure for performance and persistence

- [X] T004 Implement `AsyncConnectionPool` management in `src/core/database.py`
- [X] T005 Implement Redis client and basic cache wrappers in `src/core/cache.py`
- [X] T006 [P] Create base Pydantic schemas for common API responses in `src/api/schemas/common.py`
- [X] T007 [P] Initialize FastAPI app with lifecycle events (DB/Redis startup/shutdown) in `src/main.py`

**Checkpoint**: Foundation ready - high-scale connection management and caching layer initialized.

---

## Phase 3: User Story 1 - Browse Product Categories (Priority: P1)

**Goal**: Provide a cached endpoint for category navigation.

**Independent Test**: `GET /categories` returns 200 OK with list of categories; verify Redis contains `categories_list` key after first call.

### Implementation for User Story 1

- [X] T008 [P] [US1] Create Category Pydantic models in `src/api/schemas/category.py`
- [X] T009 [US1] Implement Category business logic and caching in `src/services/category_service.py`
- [X] T010 [US1] Create category routes and register in `src/api/routes/categories.py`
- [X] T011 [US1] Integrate category routes in `src/main.py`

**Checkpoint**: User Story 1 functional and cached for 1 hour.

---

## Phase 4: User Story 2 - Search and Filter Products (Priority: P1)

**Goal**: Enable product discovery with search-to-cache optimization for popular queries.

**Independent Test**: `GET /products?q=keyword` returns matching products; repeated calls for the same keyword show significantly lower latency.

### Implementation for User Story 2

- [X] T012 [P] [US2] Create Product Pydantic models in `src/api/schemas/product.py`
- [X] T013 [US2] Implement keyword tracking and search-to-cache logic in `src/services/product_service.py`
- [X] T014 [US2] Implement product search routes with filtering in `src/api/routes/products.py`
- [X] T015 [US2] Integrate product routes in `src/main.py`

---

## Phase 5: User Story 3 - View Detailed Product Information (Priority: P1)

**Goal**: Detailed product view with stock-change invalidation strategy.

**Independent Test**: `GET /products/{id}` returns details; verify that changing stock in DB (or mock) invalidates the individual product cache.

### Implementation for User Story 3

- [X] T016 [US3] Add detailed product retrieval and stock-aware caching in `src/services/product_service.py`
- [X] T017 [US3] Implement detailed view endpoint in `src/api/routes/products.py`

---

## Phase N: Polish & Cross-Cutting Concerns

**Purpose**: Optimization and Documentation

- [X] T018 [P] Document API endpoints using FastAPI's built-in OpenAPI/Swagger
- [X] T019 Refactor cache keys for consistency across services
- [X] T020 Final validation of `AsyncConnectionPool` settings under simulated load

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies.
- **Foundational (Phase 2)**: Depends on Setup (T001-T003).
- **User Stories (Phase 3-5)**: All depend on Foundational completion (T007).

### User Story Dependencies

- **User Story 1**: Independent after Foundation.
- **User Story 2**: Independent after Foundation.
- **User Story 3**: Independent after Foundation; can share `ProductService` with US2.

### Parallel Opportunities

- T008 [US1] and T012 [US2] (Schema creation) can run in parallel.
- Service implementation for Categories and Products can be done in parallel once schemas are ready.

---

## Implementation Strategy

### MVP First (User Story 1 & 2)

1. Complete Setup and Foundational layers.
2. Deliver Category browsing (US1) and Product search (US2).
3. These deliver the core "Discovery" value of the API.

### Incremental Delivery

1. Foundation (DB/Redis Pool)
2. US1 (Categories + 1h Cache)
3. US2 (Search + Popularity Tracking)
4. US3 (Detail View + Stock Invalidation)
