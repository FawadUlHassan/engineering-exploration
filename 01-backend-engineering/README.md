# Mini URL Shortener

A REST API application that generates short URLs, redirects
visitors and tracks link usage.

## Technologies

- Python
- FastAPI
- Uvicorn
- SQLite
- Pydantic

## Features

- URL validation
- Random short-code generation
- Persistent database storage
- HTTP redirection
- Click tracking
- Interactive API documentation

## Installation

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Run

```bash
python -m uvicorn main:app --reload
```

## API Documentation

http://localhost:8000/docs

## Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | / | Application status |
| POST | /shorten | Generate short URL |
| GET | /r/{code} | Redirect visitor |
| GET | /stats/{code} | Retrieve statistics |

## Concepts Practiced

- REST API development
- HTTP requests and responses
- Database operations
- Input validation
- Error handling
- Business logic

## Project Status

Educational prototype intended for local development.
