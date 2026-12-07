# User Profile Card Generator

A form-based web application built with **Python (Flask)** and vanilla **HTML/CSS/JavaScript** that demonstrates handling `POST` requests, backend data processing, and dynamic UI rendering.

## Features
- Input form for full name, role, bio, profile image URL, location, comma-separated skills, and 5 gradient card themes
- Quick test avatar buttons with automatic initials fallback if an image URL is empty or broken
- Flask `POST /api/profile` endpoint that validates fields, generates a `@handle` and initials, parses skill tags, calculates bio word/skill stats, and appends a timestamp
- Dynamic profile card rendering without page reloads using the `fetch` API
- Built-in Backend JSON Inspector displaying the raw server response

## Project Structure
```text
task2-profile-card-generator/
├── app.py
├── requirements.txt
├── README.md
└── templates/
    └── index.html
```

## Request-Response Flow
1. **`GET /`** — Flask serves `index.html`.
2. **`POST /api/profile`** — JavaScript sends form inputs as JSON to Flask.
3. **Backend Processing** — Flask validates required fields (`name`, `bio`), cleans the image URL, formats the handle/initials/skills, and returns a `200 OK` JSON payload.
4. **UI Update** — JavaScript renders the formatted profile card and updates the JSON inspector on the same page.

## Run Locally
1. Navigate to the project folder:
   ```bash
   cd task2-profile-card-generator
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Start the Flask server:
   ```bash
   python app.py
   ```
4. Open `http://127.0.0.1:5000` in your browser.