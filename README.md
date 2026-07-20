# 📚 Bookstore API

A RESTful API built with **FastAPI**, **SQLModel**, and **PostgreSQL** for managing a bookstore inventory. The API allows users to create, retrieve, update, delete, and search books while maintaining data integrity through validation.

---

## 🚀 Features

* Create a new book
* Retrieve all books
* Retrieve a book by ID
* Update book information
* Delete a book
* Search books by title or author
* PostgreSQL database integration
* Automatic API documentation with Swagger UI
* Data validation using SQLModel and Pydantic

---

## 🛠️ Technologies Used

* Python 3.12+
* FastAPI
* SQLModel
* PostgreSQL
* Docker & Docker Compose
* Uvicorn
* Psycopg2

---

## 📂 Project Structure

```text
bookstore-api/
│
├── database/
│   ├── __init__.py
│   └── session.py
│
├── models/
│   ├── __init__.py
│   └── book.py
│
├── docker-compose.yml
├── main.py
├── pyproject.toml
└── README.md
```

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/NjeriMuiruri2005/Bookstore-api
cd bookstore-api
```

### 2. Create and activate the virtual environment

```bash
uv venv
```

Activate the environment.

Windows

```bash
.venv\Scripts\activate
```

Linux/macOS

```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
uv sync
```

---

## 🐳 Start PostgreSQL

Run the PostgreSQL container using Docker Compose.

```bash
docker compose up -d
```

Verify the container is running.

```bash
docker ps
```

---

## ▶️ Run the API

```bash
uv run uvicorn main:app --reload
```

The API will be available at:

```
http://127.0.0.1:8000
```

---

## 📖 API Documentation

Swagger UI

```
http://127.0.0.1:8000/docs
```

ReDoc

```
http://127.0.0.1:8000/redoc
```

---

## 📚 Book Model

Each book contains the following fields:

| Field          | Type     |
| -------------- | -------- |
| id             | Integer  |
| title          | String   |
| author         | String   |
| isbn           | String   |
| published_year | Integer  |
| price          | Float    |
| stock          | Integer  |
| available      | Boolean  |
| created_at     | DateTime |
| updated_at     | DateTime |

---

## 📌 API Endpoints

| Method | Endpoint           | Description                     |
| ------ | ------------------ | ------------------------------- |
| POST   | `/books`           | Create a new book               |
| GET    | `/books`           | List all books                  |
| GET    | `/books/{book_id}` | Retrieve a book by ID           |
| PATCH  | `/books/{book_id}` | Update a book                   |
| DELETE | `/books/{book_id}` | Delete a book                   |
| GET    | `/books/search?q=` | Search books by title or author |

---


