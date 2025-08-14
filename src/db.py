import psycopg2
import numpy as np
from config import DB_NAME, DB_USER, DB_PASSWORD, DB_HOST, DB_PORT

def get_connection():
    return psycopg2.connect(
        dbname=DB_NAME,
        user=DB_USER,
        password=DB_PASSWORD,
        host=DB_HOST,
        port=DB_PORT
    )

def create_table():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("CREATE EXTENSION IF NOT EXISTS vector;")
    cur.execute("""
        CREATE TABLE IF NOT EXISTS images (
            id SERIAL PRIMARY KEY,
            path TEXT,
            caption TEXT,
            embedding vector(512)
        );
    """)
    conn.commit()
    cur.close()
    conn.close()

def insert_image(path: str, caption: str, embedding: np.ndarray):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO images (path, caption, embedding) VALUES (%s, %s, %s)",
        (path, caption, embedding.tolist())
    )
    conn.commit()
    cur.close()
    conn.close()

def search_images(query_embedding: np.ndarray, limit=5):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "SELECT path, caption, embedding <-> %s::vector AS distance "
        "FROM images ORDER BY distance ASC LIMIT %s",
        (query_embedding.tolist(), limit)
    )
    results = cur.fetchall()
    cur.close()
    conn.close()
    return results