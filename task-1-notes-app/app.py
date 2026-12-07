import sqlite3
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)
DB_NAME = "notes.db"

def get_db():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with get_db() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS notes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT DEFAULT '',
                content TEXT NOT NULL,
                category TEXT DEFAULT 'Personal',
                color TEXT DEFAULT 'white',
                pinned INTEGER DEFAULT 0,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP
            )
        """)
        # Auto-migrate existing notes.db without losing old notes
        existing_cols = {
            row["name"] for row in conn.execute("PRAGMA table_info(notes)").fetchall()
        }
        migrations = {
            "title": "ALTER TABLE notes ADD COLUMN title TEXT DEFAULT ''",
            "category": "ALTER TABLE notes ADD COLUMN category TEXT DEFAULT 'Personal'",
            "color": "ALTER TABLE notes ADD COLUMN color TEXT DEFAULT 'white'",
            "pinned": "ALTER TABLE notes ADD COLUMN pinned INTEGER DEFAULT 0",
            "updated_at": "ALTER TABLE notes ADD COLUMN updated_at TIMESTAMP",
        }
        for col, sql in migrations.items():
            if col not in existing_cols:
                conn.execute(sql)

@app.route("/")
def index():
    return render_template("index.html")

# Fetch all notes (pinned first, then newest)
@app.route("/api/notes", methods=["GET"])
def get_notes():
    with get_db() as conn:
        rows = conn.execute("""
            SELECT id, title, content, category, color, pinned, created_at, updated_at
            FROM notes
            ORDER BY pinned DESC, id DESC
        """).fetchall()
    return jsonify([dict(row) for row in rows])

# Create a new note
@app.route("/api/notes", methods=["POST"])
def add_note():
    data = request.get_json() or {}
    title = (data.get("title") or "").strip()
    content = (data.get("content") or "").strip()
    category = (data.get("category") or "Personal").strip()
    color = (data.get("color") or "white").strip()
    pinned = 1 if data.get("pinned") else 0

    if not content:
        return jsonify({"error": "Note content cannot be empty"}), 400

    with get_db() as conn:
        cursor = conn.execute(
            """
            INSERT INTO notes (title, content, category, color, pinned)
            VALUES (?, ?, ?, ?, ?)
            """,
            (title, content, category, color, pinned),
        )
        row = conn.execute(
            "SELECT * FROM notes WHERE id = ?", (cursor.lastrowid,)
        ).fetchone()

    return jsonify(dict(row)), 201

# Edit an existing note
@app.route("/api/notes/<int:note_id>", methods=["PUT"])
def update_note(note_id):
    data = request.get_json() or {}
    title = (data.get("title") or "").strip()
    content = (data.get("content") or "").strip()
    category = (data.get("category") or "Personal").strip()
    color = (data.get("color") or "white").strip()

    if not content:
        return jsonify({"error": "Note content cannot be empty"}), 400

    with get_db() as conn:
        cursor = conn.execute(
            """
            UPDATE notes
            SET title = ?, content = ?, category = ?, color = ?, updated_at = CURRENT_TIMESTAMP
            WHERE id = ?
            """,
            (title, content, category, color, note_id),
        )
        if cursor.rowcount == 0:
            return jsonify({"error": "Note not found"}), 404

        row = conn.execute("SELECT * FROM notes WHERE id = ?", (note_id,)).fetchone()

    return jsonify(dict(row)), 200

# Toggle pin status
@app.route("/api/notes/<int:note_id>/pin", methods=["PATCH"])
def toggle_pin(note_id):
    with get_db() as conn:
        row = conn.execute("SELECT pinned FROM notes WHERE id = ?", (note_id,)).fetchone()
        if not row:
            return jsonify({"error": "Note not found"}), 404

        new_pin = 0 if row["pinned"] else 1
        conn.execute("UPDATE notes SET pinned = ? WHERE id = ?", (new_pin, note_id))
        updated = conn.execute("SELECT * FROM notes WHERE id = ?", (note_id,)).fetchone()

    return jsonify(dict(updated)), 200

# Delete a note
@app.route("/api/notes/<int:note_id>", methods=["DELETE"])
def delete_note(note_id):
    with get_db() as conn:
        cursor = conn.execute("DELETE FROM notes WHERE id = ?", (note_id,))
        if cursor.rowcount == 0:
            return jsonify({"error": "Note not found"}), 404

    return jsonify({"deleted": note_id}), 200

if __name__ == "__main__":
    init_db()
    app.run(debug=True)