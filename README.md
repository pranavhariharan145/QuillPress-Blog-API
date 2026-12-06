# QuillPress Blog API (v1.0.0 — OAS 3.0)

A full CRUD REST API for managing blog posts built with **Django**, **Django REST Framework**, **`django-filter`**, and **`drf-spectacular`** (OpenAPI 3.0 / Swagger UI).

- **Base URL:** `http://127.0.0.1:8000/api/v1/`
- **Swagger UI:** `http://127.0.0.1:8000/api/docs/`
- **OpenAPI 3.0 Schema:** `http://127.0.0.1:8000/api/schema/`
- **Authentication:** Session / Basic Auth (`IsAuthenticatedOrReadOnly` + author-only write permissions)

---

## Features

- Full CRUD operations (`GET`, `POST`, `PUT`, `PATCH`, `DELETE`) on `/api/v1/posts/`
- Automatic unique slug generation on post creation
- Author-level write permissions (`IsAuthenticatedOrReadOnly` + `IsAuthorOrReadOnly`)
- Filtering (`status`, `author`, `author_username`, `created_after`, `created_before`), search (`title`, `body`), and ordering
- Page-number pagination (`10` items per page)
- Interactive Swagger UI (`/api/docs/`) and OpenAPI 3.0 schema (`/api/schema/`)

---

## Quick Start

```bash
# 1. Create and activate virtual environment
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate

# 2. Install dependencies
pip install "Django>=6.1,<6.2" djangorestframework django-filter drf-spectacular

# 3. Apply migrations and create an admin/author user
python manage.py migrate
python manage.py createsuperuser

# 4. Run the development server
python manage.py runserver
```

Open **`http://127.0.0.1:8000/api/docs/`** in your browser to explore and test endpoints interactively.

---

## API Walkthrough & Screenshots

> **Note:** Save your screenshots in `docs/images/` using the filenames below (and remember to crop or blur the `Authorization: Basic ...` header in the third screenshot before pushing to a public repo).

### 1. Interactive OpenAPI 3.0 / Swagger UI Overview
All `v1` post endpoints and request/response schemas (`Post`, `PatchedPost`, `PaginatedPostList`) are documented and testable from `/api/docs/`:

![QuillPress Blog API Swagger UI Overview](screenshot/swagger-overview.png)

### 2. Creating a Blog Post (`POST /api/v1/posts/`)
Authenticated users can submit a JSON payload with `title`, `body`, and `status` to create a new post (`201 Created`):

![Creating a Blog Post in Swagger UI](screenshot/swagger-create-post.png)

### 3. Retrieving a Blog Post (`GET /api/v1/posts/{id}/`)
Fetching `/api/v1/posts/1/` returns `200 OK` along with the auto-generated `slug`, `author_username`, and timestamps:

![Retrieving a Blog Post in Swagger UI](screenshot/swagger-get-post.png)

### 4. Vanilla JS login Page:
Integrated Simple JS login page

![login](screenshot/JS_updates.png)

### 5. Vanilla JS Updates Page:
Can perform Add, Edit and remove stuf without reloading the page

![Updates](screenshot/JS_updates.png)

---

## Endpoints Overview

| Method | Endpoint | Description | Auth Required |
| :--- | :--- | :--- | :--- |
| `GET` | `/api/v1/posts/` | List all posts (paginated, filterable, searchable) | No (Read-only) |
| `POST` | `/api/v1/posts/` | Create a new blog post | Yes |
| `GET` | `/api/v1/posts/{id}/` | Retrieve a single blog post by ID | No (Read-only) |
| `PUT` | `/api/v1/posts/{id}/` | Replace an existing blog post | Yes (Author/Staff) |
| `PATCH` | `/api/v1/posts/{id}/` | Partially update an existing blog post | Yes (Author/Staff) |
| `DELETE` | `/api/v1/posts/{id}/` | Delete a blog post | Yes (Author/Staff) |

---

## Data Schemas

### `Post`

| Field | Type | Read-Only | Description |
| :--- | :--- | :--- | :--- |
| `id` | `integer` | Yes | Unique integer identifier for the post |
| `title` | `string` | No | Post headline (max 200 chars) |
| `slug` | `string` | Yes | Auto-generated unique URL slug derived from `title` |
| `body` | `string` | No | Full post content |
| `status` | `string` | No | Publication state (`draft` or `published`) |
| `author` | `integer` | Yes | Foreign key ID of the creating user |
| `author_username` | `string` | Yes | Username of the post author |
| `created_at` | `datetime` | Yes | ISO-8601 creation timestamp |
| `updated_at` | `datetime` | Yes | ISO-8601 last-modified timestamp |

### `PaginatedPostList`

```json
{
  "count": 1,
  "next": null,
  "previous": null,
  "results": [
    {
      "id": 1,
      "title": "Browser Test Post",
      "slug": "browser-test-post",
      "body": "Created directly from Swagger UI.",
      "status": "published",
      "author": 1,
      "author_username": "pranavhariharan",
      "created_at": "2026-11-29T17:13:07.074266Z",
      "updated_at": "2026-11-29T17:13:07.074277Z"
    }
  ]
}
```

---

## Endpoint Reference & Examples

### 1. List Posts — `GET /api/v1/posts/`

Supports pagination (`PAGE_SIZE=10`), filtering, full-text search, and ordering:

- **Query Parameters:**
  - `page` — Page number (e.g., `?page=2`)
  - `status` — Filter by `draft` or `published`
  - `author` / `author_username` — Filter by author ID or exact username
  - `created_after` / `created_before` — Filter by ISO-8601 datetime range
  - `search` — Search across `title` and `body`
  - `ordering` — Sort by `created_at`, `updated_at`, or `title` (prefix `-` for descending)

### 2. Create Post — `POST /api/v1/posts/`

**Request Body (`application/json`):**

```json
{
  "title": "Browser Test Post",
  "body": "Created directly from Swagger UI.",
  "status": "published"
}
```

**Response (`201 Created`):**

```json
{
  "id": 1,
  "title": "Browser Test Post",
  "slug": "browser-test-post",
  "body": "Created directly from Swagger UI.",
  "status": "published",
  "author": 1,
  "author_username": "pranavhariharan",
  "created_at": "2026-11-29T17:13:07.074266Z",
  "updated_at": "2026-11-29T17:13:07.074277Z"
}
```

### 3. Retrieve Post — `GET /api/v1/posts/{id}/`

**Path Parameter:**
- `id` (`integer`, required) — Unique integer value identifying the post.

**Response (`200 OK`):**

```json
{
  "id": 1,
  "title": "Browser Test Post",
  "slug": "browser-test-post",
  "body": "Created directly from Swagger UI.",
  "status": "published",
  "author": 1,
  "author_username": "pranavhariharan",
  "created_at": "2026-11-29T17:13:07.074266Z",
  "updated_at": "2026-11-29T17:13:07.074277Z"
}
```

### 4. Update & Delete Post — `PUT`, `PATCH`, `DELETE /api/v1/posts/{id}/`

- **`PUT /api/v1/posts/{id}/`** — Full update (requires `title`, `body`, and `status`).
- **`PATCH /api/v1/posts/{id}/`** — Partial update (e.g., `{"status": "draft"}`).
- **`DELETE /api/v1/posts/{id}/`** — Deletes the post and returns `204 No Content`.