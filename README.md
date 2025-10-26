# 🎬 FastAPI Movie App

A simple backend project built with **FastAPI**, **SQLAlchemy**, and **PostgreSQL** to learn how APIs and databases work together using Python.


## 📚 Table of Contents

- [Description](#📋-description)
- [Technologies Used](#🛠️-technologies-used)
- [Requirements](#🗒️-requirements)
- [Installation](#📥-installation)
- [Usage](#🚀-usage)
- [Contribution](#🤝-contribution)
- [Contact](#📧-contact)

## 📋 Description

This project is a simple movie management API that allows users to perform CRUD (Create, Read, Update, Delete) operations on movies.
It demonstrates how to use FastAPI with SQLAlchemy ORM and PostgreSQL for backend development.

Features include:

- ✅ Add new movies

- 🎞️ Fetch all movies

- 🔍 Get movie by ID

- ✏️ Update existing movie

- ❌ Delete movie

## 🛠️ Technologies Used
- 🐍 Python 3.10+

-   ⚡ FastAPI – Web framework for building fast APIs

-   🧱 SQLAlchemy – ORM for database operations

- 🐘 PostgreSQL – Database for storing movie data
- 📦 Pydantic – Data validation and serialization
- 🚀 Uvicorn – ASGI server for running the FastAPI app

## 🗒️ Requirements

Before you begin, ensure you have the following installed:
- Python 3.10+
- PostgreSQL database running locally
- pip (Python package manager)
- Virtual environment (optional but recommended)

## 📥 Installation

1. Clone the repository
    ```bash
    git clone git@github.com:shailajanimmagari7/python-fastapi-movie-app.git
   cd python-fastapi-movie-app

   ```

2. Create and activate a virtual environment
   ```bash
   python3 -m venv venv
   source venv/bin/activate  
   ```
3. Install the required dependencies
   ```bash
   pip install fastapi uvicorn sqlalchemy psycopg2-binary pydantic
   ```
4. Alternatively, you can install everything from the requirements.txt file:
   ```bash
   pip install -r requirements.txt
   ```

## 🚀 Usage

1. Navigate to your project root directory
   ```bash
   cd python-fastapi-movie-app
   ```
2.  Activate your virtual environment
    ```bash
    source venv/bin/activate
    ```
3. Run the FastAPI application using Uvicorn
   ```bash
   uvicorn backend.main:app --reload
   ```
4. Access API documentation
- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

## 🤝 Contribution:
-   If you'd like to contribute, follow these steps:
- Clone repository:
    ```bash
   git clone git@github.com:your-username/python-fastapi-movie-app.git
  cd python-fastapi-movie-app
    ```
- Create a new branch for your feature.
    ```bash
    git checkout -b branch-name
    ```
- Push your branch to GitHub:
    ```bash
    git push origin branch-name
    ```
- Open a Pull Request to *main* branch.

## 📧 Contact:
For any questions or queries, 
please contact, [nimmagarishailaja@gmail.com](nimmagarishailaja@gmail.com)

### Thank You 😃