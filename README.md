# Blog API

A RESTful Blog API built with **Django** and **Django REST Framework**.

This project is a backend portfolio project focused on building a clean and maintainable REST API with custom authentication, JWT security, CRUD operations, comments, pagination, search, filtering, and object-level permissions.

---

# Features

* Custom user model with email-based authentication
* JWT authentication with access and refresh tokens
* PostgreSQL database integration
* RESTful API architecture using Django REST Framework
* Post, Category, Tag, and Comment management
* Full CRUD operations
* Automatic slug generation with collision handling
* Post status management:

  * Draft
  * Published
  * Archived
* Automatic publication timestamp handling
* Global API pagination
* Search support
* API filtering
* Object-level permissions
* Admin override permissions
* Django Admin configuration
* API versioning using `/api/v1/`

---

# Tech Stack

* **Language:** Python
* **Framework:** Django
* **API Framework:** Django REST Framework
* **Authentication:** djangorestframework-simplejwt
* **Filtering:** django-filter
* **Database:** PostgreSQL
* **Environment Management:** python-dotenv
* **Image Processing:** Pillow
* **Version Control:** Git / GitHub

---

# Project Structure

```text
blog_API/
│
├── apps/
│   ├── accounts/
│   │   ├── models.py
│   │   ├── managers.py
│   │   ├── admin.py
│   │   └── urls.py
│   │
│   ├── posts/
│   │   ├── models.py
│   │   ├── serializers.py
│   │   ├── permissions.py
│   │   ├── views.py
│   │   ├── admin.py
│   │   └── urls.py
│   │
│   └── comments/
│       ├── models.py
│       ├── serializers.py
│       ├── permissions.py
│       ├── views.py
│       ├── admin.py
│       └── urls.py
│
├── config/
│   ├── settings.py
│   ├── urls.py
│   ├── paginations.py
│   └── wsgi.py
│
├── manage.py
└── requirements.txt
```

---

# Database Models

## CustomUser

A custom user model that uses email instead of username for authentication.

Features:

* Email-based login
* Custom user manager
* Extensible Django user model

Authentication field:

```text
email
```

---

## Category

Represents blog categories.

Fields:

* Name
* Slug
* Created timestamp

Features:

* Unique slug generation
* Automatic slug collision handling

---

## Tag

Represents post tags.

Fields:

* Name
* Slug
* Created timestamp

Features:

* Unique slug generation
* Automatic slug collision handling

---

## Post

Represents the main blog content.

Fields:

* Title
* Slug
* Content
* Image
* Status
* Author
* Category
* Tags
* Created timestamp
* Updated timestamp
* Published timestamp

Post statuses:

```text
draft
published
archived
```

When a post is published for the first time, the publication timestamp is automatically stored.

Relationships:

```text
CustomUser 1 ---- * Post
Category   1 ---- * Post
Tag        * ---- * Post
```

---

## Comment

Represents user comments on blog posts.

Fields:

* Post
* Author
* Body
* Created timestamp
* Updated timestamp

Relationships:

```text
Post       1 ---- * Comment
CustomUser 1 ---- * Comment
```

Behavior:

* Deleting a post also deletes its related comments.
* Deleting a user keeps the comment and sets its author to null.
* Comments are ordered by newest first.

---

# Authentication

The API uses JWT authentication with access and refresh tokens.

Authentication endpoints:

```http
POST /api/v1/auth/login/
POST /api/v1/auth/refresh/
```

Example login response:

```json
{
  "access": "access_token",
  "refresh": "refresh_token"
}
```

Authenticated requests use the following header:

```text
Authorization: Bearer <access_token>
```

---

# Permissions

The API uses custom permission classes for access control.

## Category & Tag

Public users can read categories and tags:

```text
GET
```

Only staff users can modify them:

```text
POST
PUT
PATCH
DELETE
```

---

## Post

Public users can read posts:

```text
GET
```

Authenticated users can create posts:

```text
POST
```

Post authors can modify their own posts:

```text
PUT
PATCH
DELETE
```

Staff users can manage all posts regardless of ownership.

---

## Comment

Public users can read comments:

```text
GET
```

Authenticated users can create comments:

```text
POST
```

Comment owners can modify their own comments:

```text
PUT
PATCH
DELETE
```

Staff users can manage all comments regardless of ownership.

---

# API Endpoints

## Authentication

```http
POST /api/v1/auth/login/
POST /api/v1/auth/refresh/
```

---

## Posts

```http
GET     /api/v1/posts/
POST    /api/v1/posts/

GET     /api/v1/posts/{id}/
PUT     /api/v1/posts/{id}/
PATCH   /api/v1/posts/{id}/
DELETE  /api/v1/posts/{id}/
```

---

## Categories

```http
GET     /api/v1/categories/
POST    /api/v1/categories/

GET     /api/v1/categories/{id}/
PUT     /api/v1/categories/{id}/
PATCH   /api/v1/categories/{id}/
DELETE  /api/v1/categories/{id}/
```

---

## Tags

```http
GET     /api/v1/tags/
POST    /api/v1/tags/

GET     /api/v1/tags/{id}/
PUT     /api/v1/tags/{id}/
PATCH   /api/v1/tags/{id}/
DELETE  /api/v1/tags/{id}/
```

---

## Comments

```http
GET     /api/v1/comments/
POST    /api/v1/comments/

GET     /api/v1/comments/{id}/
PUT     /api/v1/comments/{id}/
PATCH   /api/v1/comments/{id}/
DELETE  /api/v1/comments/{id}/
```

---

# Pagination

All list endpoints use global page-number pagination.

The default page size is:

```text
10 items
```

Example:

```http
GET /api/v1/posts/?page=2
```

Paginated responses follow this structure:

```json
{
  "count": 25,
  "next": "http://127.0.0.1:8000/api/v1/posts/?page=2",
  "previous": null,
  "results": []
}
```

---

# Search

Search is available through the `search` query parameter.

## Posts

Search fields:

* Title
* Slug
* Content

Example:

```http
GET /api/v1/posts/?search=django
```

## Categories

Search field:

* Name

```http
GET /api/v1/categories/?search=backend
```

## Tags

Search field:

* Name

```http
GET /api/v1/tags/?search=python
```

## Comments

Search field:

* Body

```http
GET /api/v1/comments/?search=great
```

---

# Filtering

Filtering is implemented using `django-filter`.

## Posts

Available filters:

* Status
* Author
* Category

Examples:

```http
GET /api/v1/posts/?status=draft
GET /api/v1/posts/?author=1
GET /api/v1/posts/?category=2
```

---

## Comments

Available filters:

* Post
* Author

Examples:

```http
GET /api/v1/comments/?post=1
GET /api/v1/comments/?author=1
```

---

# Installation

Clone the repository:

```bash
git clone <repository-url>
cd blog_API
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Linux:

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

# Environment Variables

Create a `.env` file in the project root:

```env
DB_NAME=
DB_USER=
DB_PASSWORD=
DB_HOST=
DB_PORT=
```

---

# Database Setup

Run migrations:

```bash
python manage.py migrate
```

Create an admin user:

```bash
python manage.py createsuperuser
```

---

# Run Project

Start the development server:

```bash
python manage.py runserver
```

The API will be available at:

```text
http://127.0.0.1:8000/api/v1/
```

---

# Current Version

```text
v2.0.0
```

Version 2 includes:

* Custom user authentication
* JWT authentication
* PostgreSQL integration
* Post CRUD
* Category CRUD
* Tag CRUD
* Comment CRUD
* Automatic slug handling
* Post publication status management
* Pagination
* Search
* Filtering
* Object-level permissions
* Staff/admin override permissions
* Django Admin integration

---

# Main Dependencies

```text
Django
djangorestframework
djangorestframework-simplejwt
django-filter
psycopg2-binary
python-dotenv
Pillow
```

---

## Author

Backend Developer Portfolio Project

Built with Django & Django REST Framework.
