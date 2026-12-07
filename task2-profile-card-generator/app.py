import re
from datetime import datetime
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

ALLOWED_THEMES = {"sunset", "ocean", "violet", "mint", "midnight"}

def make_handle(name: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "_", name.lower()).strip("_")
    return f"@{slug or 'user'}"

def make_initials(name: str) -> str:
    parts = [p[0].upper() for p in name.split() if p]
    return "".join(parts[:2]) or "U"

def clean_url(url: str) -> str:
    url = (url or "").strip()
    if url and re.match(r"^https?://", url, re.IGNORECASE):
        return url
    return ""

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/profile", methods=["POST"])
def generate_profile():
    data = request.get_json() or {}

    name = (data.get("name") or "").strip()
    role = (data.get("role") or "Full-Stack Developer").strip()
    bio = (data.get("bio") or "").strip()
    location = (data.get("location") or "Chennai, India").strip()
    image_url = clean_url(data.get("image_url", ""))
    raw_skills = data.get("skills") or ""
    theme = (data.get("theme") or "sunset").strip().lower()

    if not name:
        return jsonify({"error": "Name is required."}), 400
    if not bio:
        return jsonify({"error": "Bio is required."}), 400
    if theme not in ALLOWED_THEMES:
        theme = "sunset"

    # Parse comma-separated skills (max 6 tags)
    skills = [s.strip() for s in raw_skills.split(",") if s.strip()][:6]

    # Backend-processed formatted card payload
    profile_card = {
        "name": name,
        "handle": make_handle(name),
        "initials": make_initials(name),
        "role": role,
        "bio": bio,
        "location": location,
        "image_url": image_url,
        "skills": skills,
        "theme": theme,
        "stats": {
            "bio_words": len(bio.split()),
            "skill_count": len(skills),
        },
        "generated_at": datetime.now().strftime("%d %b %Y, %I:%M %p"),
    }

    return jsonify(profile_card), 200

if __name__ == "__main__":
    app.run(debug=True)