from __future__ import annotations

import sqlite3

from db import get_connection

def create_item(title: str, description: str | None, completed: bool):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO todos (title, description, completed) VALUES (?, ?, ?)",
        (title, description, completed)
    )
    conn.commit()
    item_id = cursor.lastrowid
    conn.close()
    return item_id

def get_all_items():
    conn = get_connection()
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM todos")
    rows = cursor.fetchall()
    conn.close()
    return [dict(row) for row in rows]

def get_item_by_id(item_id: int):
    conn = get_connection()
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM todos WHERE id = ?", (item_id,))
    row = cursor.fetchone()
    conn.close()
    return dict(row) if row else None

def update_item(item_id: int, data: dict):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id FROM todos WHERE id = ?", (item_id,))
    if cursor.fetchone() is None:
        conn.close()
        return False

    updates = []
    values = []
    for field, value in data.items():
        updates.append(f"{field} = ?")
        values.append(value)

    if updates:
        values.append(item_id)
        query = f"UPDATE todos SET {', '.join(updates)} WHERE id = ?"
        cursor.execute(query, values)
        conn.commit()

    conn.close()
    return True

def delete_item(item_id: int):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM todos WHERE id = ?", (item_id,))
    deleted = cursor.rowcount > 0
    conn.commit()
    conn.close()
    return deleted
