# SPDX-License-Identifier: MIT
"""memo-web: CLI와 별도의 MySQL 데이터로 동작하는 로컬 실습용 웹판."""
import os

import pymysql
from flask import Flask, jsonify, request

app = Flask(__name__)


def db():
    return pymysql.connect(
        host=os.environ.get("DB_HOST", "db"),
        user=os.environ.get("DB_USER", "memo"),
        password=os.environ["DB_PASSWORD"],
        database=os.environ.get("DB_NAME", "memo"),
        charset="utf8mb4",
        connect_timeout=3,
        read_timeout=3,
        cursorclass=pymysql.cursors.DictCursor,
        autocommit=True,
    )


@app.get("/health")
def health():
    try:
        with db() as conn, conn.cursor() as cur:
            cur.execute("SELECT id FROM memos LIMIT 1")
            cur.fetchone()
    except pymysql.MySQLError:
        return jsonify(status="unavailable"), 503
    return jsonify(status="ok")


@app.get("/memos")
def list_memos():
    with db() as conn, conn.cursor() as cur:
        cur.execute("SELECT id, text, done FROM memos ORDER BY id")
        rows = cur.fetchall()
    return jsonify([dict(r, done=bool(r["done"])) for r in rows])


@app.post("/memos")
def add_memo():
    data = request.get_json(silent=True)
    text = data.get("text") if isinstance(data, dict) else None
    if not isinstance(text, str) or not text.strip():
        return jsonify(error="text is required"), 400
    text = text.strip()
    if len(text) > 200:
        return jsonify(error="text exceeds 200 characters"), 400
    with db() as conn, conn.cursor() as cur:
        cur.execute("INSERT INTO memos (text) VALUES (%s)", (text,))
        memo_id = cur.lastrowid
    return jsonify(id=memo_id, text=text, done=False), 201


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
