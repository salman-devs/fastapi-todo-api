# FastAPI Todo API

A simple backend REST API built with **FastAPI**, **SQLAlchemy**, and **MySQL** that allows users to create, read, update, and delete todo tasks.

This project demonstrates a basic backend architecture with database integration and CRUD operations.

---

## Features

* Create a new todo
* Get all todos
* Get a single todo by ID
* Update a todo
* Delete a todo
* MySQL database integration
* SQLAlchemy ORM
* Environment variable configuration

---

## Tech Stack

* Python
* FastAPI
* SQLAlchemy
* MySQL
* Pydantic
* Uvicorn

---

## Project Structure

```
Todo api/
│
├── app/
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   └── routers.py
│
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

---

## Installation

Clone the repository:

```
git clone https://github.com/yourusername/fastapi-todo-api.git
```

Navigate into the project folder:

```
cd fastapi-todo-api
```

Create a virtual environment:

```
python -m venv venv
```

Activate the virtual environment:

Windows:

```
venv\Scripts\activate
```

Install dependencies:

```
pip install -r requirements.txt
```

---

## Environment Variables

Create a `.env` file in the project root and add:

```
DATABASE_URL=mysql+pymysql://username:password@localhost:3306/todos_db
```

Example:

```
DATABASE_URL=mysql+pymysql://root:password@localhost:3306/todos_db
```

---

## Run the Server

Start the FastAPI server:

```
uvicorn app.main:app --reload
```

API will run at:

```
http://127.0.0.1:8000
```

Interactive API documentation:

```
http://127.0.0.1:8000/docs
```

---

## API Endpoints

| Method | Endpoint    | Description       |
| ------ | ----------- | ----------------- |
| POST   | /todos      | Create a todo     |
| GET    | /todos      | Get all todos     |
| GET    | /todos/{id} | Get a single todo |
| PUT    | /todos/{id} | Update a todo     |
| DELETE | /todos/{id} | Delete a todo     |

---

## Example Todo Object

```
{
  "id": 1,
  "title": "Learn FastAPI",
  "completed": false
}
```

---

## Future Improvements

* Authentication (JWT)
* Pagination
* User accounts
* Docker deployment

---

## Author

Built by **Salman** as a backend practice project.
