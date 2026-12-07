import os
import sqlite3
import requests
from flask import Flask, render_template, jsonify

app = Flask(__name__)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_NAME = os.path.join(BASE_DIR, "quotes.db")

def get_db():
    conn = sqlite3.connect(DB_NAME, timeout=10)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with get_db() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS quotes_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                quote TEXT NOT NULL,
                author TEXT NOT NULL,
                source TEXT DEFAULT 'External API',
                favorited INTEGER NOT NULL DEFAULT 0,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

def fetch_external_quote():
    """Fetch a random quote from an external REST API."""
    # Primary API: DummyJSON Quotes
    try:
        resp = requests.get("https://dummyjson.com/quotes/random", timeout=6)
        resp.raise_for_status()
        data = resp.json()
        if data.get("quote"):
            return data["quote"].strip(), (data.get("author") or "Unknown").strip(), "DummyJSON API"
    except requests.RequestException:
        pass

    # Secondary API fallback: ZenQuotes
    try:
        resp = requests.get("https://zenquotes.io/api/random", timeout=6)
        resp.raise_for_status()
        data = resp.json()
        if isinstance(data, list) and data and data[0].get("q"):
            return data[0]["q"].strip(), (data[0].get("a") or "Unknown").strip(), "ZenQuotes API"
    except requests.RequestException:
        pass

    return None, None, None

@app.route("/")
def index():
    return render_template("index.html")

# Fetch a new random quote from external API & save it to SQLite history
@app.route("/api/quotes/new", methods=["POST"])
def generate_quote():
    quote_text, author, source = fetch_external_quote()

    if not quote_text:
        return jsonify({"error": "Could not reach external quote API. Check your internet connection."}), 502

    with get_db() as conn:
        cursor = conn.execute(
            "INSERT INTO quotes_history (quote, author, source) VALUES (?, ?, ?)",
            (quote_text, author, source),
        )
        row = conn.execute(
            "SELECT id, quote, author, source, favorited, created_at FROM quotes_history WHERE id = ?",
            (cursor.lastrowid,),
        ).fetchone()

    return jsonify(dict(row)), 201

# Return all saved quotes (newest first)
@app.route("/api/quotes/history", methods=["GET"])
def get_history():
    with get_db() as conn:
        rows = conn.execute("""
            SELECT id, quote, author, source, favorited, created_at
            FROM quotes_history
            ORDER BY id DESC
        """).fetchall()
    return jsonify([dict(row) for row in rows]), 200

# Toggle favourite on a saved quote
@app.route("/api/quotes/<int:quote_id>/favorite", methods=["PATCH"])
def toggle_favorite(quote_id):
    with get_db() as conn:
        row = conn.execute(
            "SELECT favorited FROM quotes_history WHERE id = ?", (quote_id,)
        ).fetchone()
        if not row:
            return jsonify({"error": "Quote not found"}), 404

        new_val = 0 if row["favorited"] else 1
        conn.execute(
            "UPDATE quotes_history SET favorited = ? WHERE id = ?", (new_val, quote_id)
        )
        updated = conn.execute(
            "SELECT id, quote, author, source, favorited, created_at FROM quotes_history WHERE id = ?",
            (quote_id,),
        ).fetchone()

    return jsonify(dict(updated)), 200

# Delete a single quote from history
@app.route("/api/quotes/<int:quote_id>", methods=["DELETE"])
def delete_quote(quote_id):
    with get_db() as conn:
        cursor = conn.execute("DELETE FROM quotes_history WHERE id = ?", (quote_id,))
        if cursor.rowcount == 0:
            return jsonify({"error": "Quote not found"}), 404
    return jsonify({"deleted": quote_id}), 200

init_db()

if __name__ == "__main__":
    app.run(debug=True)