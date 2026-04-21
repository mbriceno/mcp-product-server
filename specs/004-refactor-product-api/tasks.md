# Tasks: Refactor Product API to SQLModel

**Input**: Design documents from `/specs/004-refactor-product-api/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/api.md

**Tests**: No-Test policy active for this iteration per Constitution.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Path convention: Single project structure starting from `src/` at repository root.

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and core infrastructure

- [X] T001 Create project structure per implementation plan (src/, docker/)
- [X] T002 Initialize `requirements.txt` with FastAPI, SQLModel, asyncpg, redis-async, uvicorn
- [X] T003 Create `.env.example` with DB_URL, REDIS_URL, and application settings
- [X] T004 Implement application settings management in `src/core/config.py`
- [X] T005 Implement SQLModel AsyncEngine and Session management in `src/core/database.py`
- [X] T006 Implement Redis async client initialization in `src/core/cache.py`

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core data models and base patterns

- [X] T007 [P] Implement Category SQLModel entity in `src/models/category.py`
- [X] T008 [P] Implement Product SQLModel entity in `src/models/product.py` (with relationship to Category)
- [X] T009 Implement `BaseRepository` with generic cache-aside logic in `src/repositories/base.py`

**Checkpoint**: Foundation ready - models and base repository patterns established.

---

## Phase 3: User Story 1 - Developer Productivity & Type Safety (Priority: P1)

**Goal**: Establish the Service-Repository pattern for core entities

**Independent Test**: Verify Category and Product CRUD operations work through the Service layer without raw SQL.

- [X] T010 [P] [US1] Implement `CategoryRepository` in `src/repositories/category_repo.py`
- [X] T011 [P] [US1] Implement `ProductRepository` in `src/repositories/product_repo.py`
- [X] T012 [P] [US1] Implement `CategoryService` in `src/services/category_service.py`
- [X] T013 [P] [US1] Implement `ProductService` in `src/services/product_service.py`
- [X] T014 [US1] Setup dependency injection for Repositories and Services in `src/api/v1/dependencies.py`


**Checkpoint**: Core business logic and data access layers completed.

---

## Phase 4: User Story 2 - Performance at Scale (Priority: P1)

**Goal**: Implement advanced caching and pagination features

**Independent Test**: Verify keyset pagination and search query hashing work as specified in API contracts.

- [X] T015 [US2] Implement keyset pagination logic in `ProductRepository.get_paged` in `src/repositories/product_repo.py`
- [X] T016 [US2] Implement search query hashing for Redis keys in `src/repositories/product_repo.py`
- [X] T017 [P] [US2] Implement Category routes in `src/api/v1/routes/categories.py`
- [X] T018 [P] [US2] Implement Product routes with search and detail view in `src/api/v1/routes/products.py`
- [X] T019 [US2] Initialize FastAPI app and register routers in `src/main.py`

**Checkpoint**: API functional with high-performance caching and pagination.

---

## Phase 5: User Story 3 - Environment Consistency (Priority: P2)

**Goal**: Full containerization of the stack

**Independent Test**: Stack successfully launches with `docker-compose up --build`.

- [X] T020 [US3] Create multi-stage `Dockerfile` in `docker/Dockerfile`
- [X] T021 [US3] Create `.dockerignore` in `docker/.dockerignore`
- [X] T022 [US3] Create `docker-compose.yml` defining api, db, and redis services
- [X] T023 [US3] Implement startup script to handle DB readiness and initialization

**Checkpoint**: Application fully containerized and reproducible.

---

## Final Phase: Polish & Cross-Cutting Concerns

**Purpose**: Final quality assurance and error handling

- [X] T024 Implement manual error mapping in route handlers per FR-008
- [X] T025 Add observability signals (cache hit/miss logging) per SC-004
- [X] T026 Final code cleanup and docstring updates for all tools

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - starts immediately.
- **Foundational (Phase 2)**: Depends on Phase 1 completion.
- **User Story 1 (Phase 3)**: Depends on Phase 2 completion.
- **User Story 2 (Phase 4)**: Depends on Phase 3 completion.
- **User Story 3 (Phase 5)**: Can start after Phase 1, but requires Phase 4 to be "launch-ready".
- **Polish**: Final phase after all stories are complete.

### Parallel Opportunities

- Models (T007, T008) can be developed in parallel.
- Repositories and Services (T010-T013) can be developed in parallel once foundational patterns are set.
- API Routes (T017, T018) can be developed in parallel once services are ready.
- Docker configuration (T020-T023) can start independently of application logic.

---

## Parallel Execution Examples

```bash
# Implement models in parallel
Task: "Implement Category SQLModel entity in src/models/category.py"
Task: "Implement Product SQLModel entity in src/models/product.py"

# Implement repositories in parallel
Task: "Implement CategoryRepository in src/repositories/category_repo.py"
Task: "Implement ProductRepository in src/repositories/product_repo.py"
```

---

## Implementation Strategy

### MVP First (Core Logic)
1. Complete Setup and Foundational phases.
2. Complete US1 (Service-Repository pattern).
3. Complete US2 (API and Caching).
4. **VALIDATE**: Run the application locally to ensure API functionality.

### Final Delivery
1. Complete US3 (Dockerization).
2. Apply Polish (Error handling, logging).
3. **VALIDATE**: Perform full `docker-compose` launch and verify success criteria.
