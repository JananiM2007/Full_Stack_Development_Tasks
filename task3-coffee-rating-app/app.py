import os
import sqlite3
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_NAME = os.path.join(BASE_DIR, "coffee.db")

SEED_COFFEES = [
    ("South Indian Filter Coffee", "Chikmagalur, India", "Bold chicory blend with rich frothy decoction"),
    ("Ethiopian Yirgacheffe", "Yirgacheffe, Ethiopia", "Floral jasmine aroma with bright citrus finish"),
    ("Cold Brew Nitro", "Colombia", "Velvety, creamy texture infused with nitrogen"),
    ("Sumatra Mandheling", "Sumatra, Indonesia", "Full-bodied, earthy with dark chocolate notes"),
    ("Vanilla Oat Latte", "Brazil", "Smooth espresso balanced with creamy vanilla"),
    ("Espresso Romano", "Italy", "Intense dark roast served with a twist of lemon"),
]

def get_db():
    conn = sqlite3.connect(DB_NAME, timeout=10)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn

def init_db():
    with get_db() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS items (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                origin TEXT DEFAULT '',
                notes TEXT DEFAULT '',
                votes INTEGER NOT NULL DEFAULT 0
            )
        """)
        conn.execute("""
            CREATE TABLE IF NOT EXISTS reviews (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                item_id INTEGER NOT NULL,
                author TEXT DEFAULT 'Coffee Lover',
                rating INTEGER NOT NULL CHECK(rating BETWEEN 1 AND 5),
                comment TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (item_id) REFERENCES items(id) ON DELETE CASCADE
            )
        """)
        count = conn.execute("SELECT COUNT(*) FROM items").fetchone()[0]
        if count == 0:
            conn.executemany(
                "INSERT INTO items (name, origin, notes, votes) VALUES (?, ?, ?, 0)",
                SEED_COFFEES,
            )

def serialize_item(conn, row):
    item = dict(row)
    rev_rows = conn.execute(
        """
        SELECT id, author, rating, comment, created_at
        FROM reviews
        WHERE item_id = ?
        ORDER BY id DESC
        """,
        (item["id"],),
    ).fetchall()
    reviews = [dict(r) for r in rev_rows]
    item["reviews"] = reviews
    item["review_count"] = len(reviews)
    item["avg_rating"] = (
        round(sum(r["rating"] for r in reviews) / len(reviews), 1)
        if reviews else 0.0
    )
    return item

@app.route("/")
def index():
    return render_template("index.html")

# List all coffees sorted by votes (highest first) with ratings & comments
@app.route("/items", methods=["GET"])
def get_items():
    with get_db() as conn:
        rows = conn.execute("""
            SELECT id, name, origin, notes, votes
            FROM items
            ORDER BY votes DESC, id ASC
        """).fetchall()
        result = [serialize_item(conn, row) for row in rows]
    return jsonify(result), 200

# Atomically add 1 vote; return 404 if item does not exist
@app.route("/items/<int:item_id>/vote", methods=["POST"])
def vote_item(item_id):
    with get_db() as conn:
        cursor = conn.execute(
            "UPDATE items SET votes = votes + 1 WHERE id = ?",
            (item_id,),
        )
        if cursor.rowcount == 0:
            return jsonify({"error": "Coffee item not found"}), 404

        row = conn.execute(
            "SELECT id, name, origin, notes, votes FROM items WHERE id = ?",
            (item_id,),
        ).fetchone()
        result = serialize_item(conn, row)

    return jsonify(result), 200

# Add a star rating + comment to a coffee; return 404 if item does not exist
@app.route("/items/<int:item_id>/reviews", methods=["POST"])
def add_review(item_id):
    data = request.get_json() or {}
    author = (data.get("author") or "Coffee Lover").strip() or "Coffee Lover"
    comment = (data.get("comment") or "").strip()

    try:
        rating = int(data.get("rating", 0))
    except (TypeError, ValueError):
        rating = 0

    if rating < 1 or rating > 5:
        return jsonify({"error": "Rating must be between 1 and 5"}), 400
    if not comment:
        return jsonify({"error": "Comment cannot be empty"}), 400

    with get_db() as conn:
        exists = conn.execute("SELECT id FROM items WHERE id = ?", (item_id,)).fetchone()
        if not exists:
            return jsonify({"error": "Coffee item not found"}), 404

        conn.execute(
            "INSERT INTO reviews (item_id, author, rating, comment) VALUES (?, ?, ?, ?)",
            (item_id, author, rating, comment),
        )
        row = conn.execute(
            "SELECT id, name, origin, notes, votes FROM items WHERE id = ?",
            (item_id,),
        ).fetchone()
        result = serialize_item(conn, row)

    return jsonify(result), 201

init_db()

if __name__ == "__main__":
    app.run(debug=True)