from contextlib import closing

import sqlite3
import secrets
import string

from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import RedirectResponse
from pydantic import BaseModel, HttpUrl

app = FastAPI(
    title="Mini URL Shortener",
    description="Backend Engineering Project 01",
    version="1.0"
)

DATABASE = "urls.db"

def create_database():
    with closing(sqlite3.connect(DATABASE)) as conn:

        conn.execute("""
            CREATE TABLE IF NOT EXISTS urls (
                code TEXT PRIMARY KEY,
                original_url TEXT NOT NULL,
                clicks INTEGER DEFAULT 0,
                created_at DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        """)

        conn.commit()

create_database()

class URLRequest(BaseModel):

    url: HttpUrl

def generate_code(length=6):

    characters = string.ascii_letters + string.digits

    return "".join(
            secrets.choice(characters)
            for _ in range(length)
    )

@app.get("/")
def home():

    return {
        "application": "Mini URL Shortener",
        "status": "Running",
        "documentation": "/docs"
    }

@app.post("/shorten", status_code=201)
def shorten_url(data: URLRequest, request: Request):

    original_url = str(data.url)

    with closing(sqlite3.connect(DATABASE)) as conn:

        for _ in range(10):

            code = generate_code()

            try:

                conn.execute(
                    """
                    INSERT INTO urls (code, original_url)
                    VALUES (?, ?)
                    """,
                    (code, original_url)

                )

                conn.commit()

                break

            except sqlite3.IntegrityError:

                continue

        else:

            raise HTTPException(
                status_code=500,
                detail="Unable to generate a unique code"
            )

    return {
        "original_url": original_url,
        "code": code,
        "short_url": f"{request.base_url}r/{code}"
    }

@app.get("/r/{code}")
def redirect_url(code: str):

    with closing(sqlite3.connect(DATABASE)) as conn:

        result = conn.execute(
            """
            SELECT original_url
            FROM urls
            WHERE code = ?
            """,
            (code,)
        ).fetchone()

        if result is None:

            raise HTTPException(
                status_code=404,
                detail="Short URL not found"
            )

        conn.execute(
            """
            UPDATE urls
            SET clicks = clicks + 1
            WHERE code = ?
            """,
            (code,)
        )

        conn.commit()

    return RedirectResponse(
        url=result[0],
        status_code=302
    )

@app.get("/stats/{code}")
def get_stats(code: str):

    with closing(sqlite3.connect(DATABASE)) as conn:

        conn.row_factory = sqlite3.Row

        result = conn.execute(
            """
            SELECT code, original_url, clicks, created_at
            FROM urls
            WHERE code = ?
            """,
            (code,)
        ).fetchone()

    if result is None:

        raise HTTPException(
            status_code=404,
            detail="Short URL not found"
        )

    return dict(result)
