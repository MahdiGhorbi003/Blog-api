# Blog API

A RESTful Blog API built with **Django** and **Django REST Framework**.

This project is a backend portfolio project focused on building a clean and scalable REST API with custom authentication, JWT security, CRUD operations, and permission-based access control.

---

# Features

* Custom user model with email-based authentication
* JWT authentication with access and refresh tokens
* RESTful API architecture using Django REST Framework
* Post, Category, and Tag management
* Full CRUD operations
* Automatic slug generation with collision handling
* Post status management:

  * Draft
  * Published
  * Archived
* Automatic publication timestamp handling
* Role-based permission system
* Django Admin configuration
* API versioning using `/api/v1/`
* PostgreSQL database integration

---

# Tech Stack

* **Language:** Python
* **Framework:** Django
* **API Framework:** Django REST Framework
* **Authentication:** djangorestframework-simplejwt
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
│   │   └── urls.py
│   │
│   └── posts/
│       ├── models.py
│       ├── serializers.py
│       ├── permissions.py
│       ├── views.py
│       └── urls.py
│
├── config/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── manage.py
└── requirements.txt
```

---

# Database Models

## CustomUser

A custom authentication user model based on email instead of username.

Features:

* Email-based login
* Extensible user model
* Custom user manager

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
* Automatic collision handling

---

## Tag

Represents post tags.

Fields:

* Name
* Slug
* Created timestamp

Features:

* Unique slug generation
* Automatic collision handling

---

## Post

Main blog content model.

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

When a post status changes to published, the publication time is automatically stored.

---

# Authentication

This API uses JWT authentication with access and refresh tokens.

Authentication endpoints:

```text
POST /api/v1/auth/login/
POST /api/v1/auth/refresh/
```

Example authentication response:

```json
{
    "access": "access_token",
    "refresh": "refresh_token"
}
```

For authenticated requests:

```text
Authorization: Bearer <access_token>
```

---

# Permissions

The API uses custom permission classes for access control.

## Category & Tag

Public users:

```text
GET
```

Admin users:

```text
POST
PUT
PATCH
DELETE
```

Only staff users can modify categories and tags.

---

## Post

Public users:

```text
GET
```

Authenticated users:

```text
POST
```

Authors:

```text
PUT
PATCH
DELETE
```

Only the owner of a post can update or delete it.

---

# API Endpoints

## Authentication

### Login

```http
POST /api/v1/auth/login/
```

### Refresh Token

```http
POST /api/v1/auth/refresh/
```

---

# Posts API

```http
GET     /api/v1/posts/
POST    /api/v1/posts/

GET     /api/v1/posts/{id}/
PUT     /api/v1/posts/{id}/
PATCH   /api/v1/posts/{id}/
DELETE  /api/v1/posts/{id}/
```

---

# Categories API

```http
GET     /api/v1/categories/
POST    /api/v1/categories/

GET     /api/v1/categories/{id}/
PUT     /api/v1/categories/{id}/
PATCH   /api/v1/categories/{id}/
DELETE  /api/v1/categories/{id}/
```

---

# Tags API

```http
GET     /api/v1/tags/
POST    /api/v1/tags/

GET     /api/v1/tags/{id}/
PUT     /api/v1/tags/{id}/
PATCH   /api/v1/tags/{id}/
DELETE  /api/v1/tags/{id}/
```

---

# Installation

Clone the repository:

```bash
git clone <repository-url>

cd blog_API
```

Create virtual environment:

```bash
python -m venv .venv
```

Activate virtual environment:

Linux:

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

Start development server:

```bash
python manage.py runserver
```

API will be available at:

```text
http://127.0.0.1:8000/api/v1/
```

---

# Current Version

This project currently focuses on building a clean and scalable REST API using Django REST Framework, including authentication, CRUD operations, and permission-based access control.

---

# Requirements

Main dependencies:

```text
Django
Django REST Framework
djangorestframework-simplejwt
PostgreSQL
psycopg2-binary
python-dotenv
Pillow
```

---

## Author

Backend Developer Portfolio Project

Built with Django & Django REST Framework.
