# FastAPI-Postgres-CRUD

A starter project for building a robust and scalable **CRUD API** using **FastAPI**, **PostgreSQL**, **SQLAlchemy**, and **Alembic**. This template is designed to help developers quickly set up a backend application with essential features like database migrations, ORM integration, and API documentation.

<p align="center">
  <a href="https://fastapi.tiangolo.com/"><img src="https://img.shields.io/badge/FastAPI-%23E03C31.svg?style=for-the-badge&logo=fastapi&logoColor=white" alt="FastAPI"></a>
  <a href="https://www.postgresql.org/"><img src="https://img.shields.io/badge/PostgreSQL-%232E2A47.svg?style=for-the-badge&logo=postgresql&logoColor=white" alt="PostgreSQL"></a>
  <a href="https://www.sqlalchemy.org/"><img src="https://img.shields.io/badge/SQLAlchemy-%2334A1D6.svg?style=for-the-badge&logo=sqlalchemy&logoColor=white" alt="SQLAlchemy"></a>
  <a href="https://alembic.sqlalchemy.org/"><img src="https://img.shields.io/badge/Alembic-%236C5B7B.svg?style=for-the-badge&logo=alembic&logoColor=white" alt="Alembic"></a>
  <a href="https://pydantic-docs.helpmanual.io/"><img src="https://img.shields.io/badge/Pydantic-%23FF5C8D.svg?style=for-the-badge&logo=pydantic&logoColor=white" alt="Pydantic"></a>
  <a href="https://www.uvicorn.org/"><img src="https://img.shields.io/badge/Uvicorn-%23444444.svg?style=for-the-badge&logo=uvicorn&logoColor=white" alt="Uvicorn"></a>
  <a href="https://www.python.org/"><img src="https://img.shields.io/badge/Python-%233776AB.svg?style=for-the-badge&logo=python&logoColor=white" alt="Python"></a>
</p>

## 🚀 Features

- **FastAPI**: High-performance web framework for building APIs with Python 3.7+.
- **PostgreSQL**: Reliable and scalable relational database system.
- **SQLAlchemy**: ORM for seamless database interactions.
- **Alembic**: Database migration tool for version control.
- **Pydantic**: Data validation and settings management.
- **Uvicorn**: ASGI server for serving FastAPI applications.
- **Swagger UI**: Interactive API documentation for easy testing and exploration.

## 📂 Project Structure

```bash
FastAPI-Postgres-CRUD/
├── app/
│   ├── main.py          # FastAPI application instance
│   ├── models.py        # SQLAlchemy models
│   ├── schemas.py       # Pydantic schemas
│   ├── crud.py          # CRUD operations
│   ├── database.py      # Database session management
│   └── config.py        # Configuration settings
├── alembic.ini          # Alembic configuration
├── requirements.txt     # Project dependencies
└── README.md            # Project documentation

```

## 🛠️ Prerequisites

Before you begin, ensure you have the following installed:

* Python 3.7 or higher
* PostgreSQL database
* pip (Python package installer)

## 📦 Installation

1. **Clone the repository:**

   ```bash
   git clone https://github.com/HarshitWaldia/FastAPI-Postgres-CRUD.git
   cd FastAPI-Postgres-CRUD
   ```
2. **Create and activate a virtual environment:**

   ```bash
   python -m venv myvenv
   ```

   * **Windows:**

     ```bash
     myvenv\Scripts\activate
     ```
   * **macOS/Linux:**

     ```bash
     source venv/bin/activate
     ```
3. **Install dependencies:**

   ```bash
   pip install -r requirements.txt
   ```
4. **Configure PostgreSQL database:**

   * Create a new database in PostgreSQL.
5. **Update database connection URL:**

   Modify `app/config.py` to set your database connection string:

   ```python
   SQLALCHEMY_DATABASE_URL = "postgresql://user:password@localhost/dbname"
   ```
6. **Run database migrations:**

   ```bash
   alembic upgrade head
   ```
7. **Start the FastAPI application:**

   ```bash
   uvicorn app.main:app --reload
   ```
8. **Access API documentation:**

<<<<<<< HEAD
   * Swagger UI: [http://localhost:8000/docs](http://localhost:5432/docs)
=======
5.  **Update database connection URL:**

    Modify `app/database.py` to set your database connection string:

    ```python
    SQLALCHEMY_DATABASE_URL = "postgresql://user:password@localhost/dbname"
    ```

6.  **Run database migrations:**

    ```bash
    alembic upgrade head
    ```

7.  **Start the FastAPI application:**

    ```bash
    uvicorn app.main:app --reload
    ```

8.  **Access API documentation:**

    *   Swagger UI: [http://localhost:8000/docs](http://localhost:5432/docs)
    
>>>>>>> bb82b51ac1aa1f3983f9accab9d0a837cb1673c7

## 💡 **Contributing**

Contributions are welcome!  Fork the repository and submit a pull request with your suggestions or improvements.

## 👨‍💻 **Author**

**Harshit Waldia**
