from fastapi import FastAPI, HTTPException
from fastapi.responses import RedirectResponse

from models import URLCreate
from db import init_db, get_connection
from services import generate_short_id
app = FastAPI(title="URL Shortener Service")

init_db()

@app.post("/shorten")
def shorten_url(data: URLCreate):
    url = str(data.url)
    short_id = generate_short_id(url)

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT short_id FROM urls WHERE short_id = ?",
        (short_id,)
    )
    exists = cursor.fetchone()

    if not exists:
        cursor.execute(
            "INSERT INTO urls (short_id, full_url) VALUES (?, ?)",
            (short_id, url)
        )
        conn.commit()

    conn.close()

    return {
        "short_id": short_id,
        "short_url": f"/{short_id}",
        "full_url": url
    }


@app.get("/{short_id}")
def redirect_to_url(short_id: str):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT full_url FROM urls WHERE short_id = ?",
        (short_id,)
    )
    row = cursor.fetchone()
    conn.close()

    if row is None:
        raise HTTPException(status_code=404, detail="Short URL not found")

    return RedirectResponse(url=row[0])


@app.get("/stats/{short_id}")
def get_stats(short_id: str):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT short_id, full_url, created_at FROM urls WHERE short_id = ?",
        (short_id,)
    )
    row = cursor.fetchone()
    conn.close()

    if row is None:
        raise HTTPException(status_code=404, detail="Short URL not found")

    return {
        "short_id": row[0],
        "full_url": row[1],
        "created_at": row[2]
    }
