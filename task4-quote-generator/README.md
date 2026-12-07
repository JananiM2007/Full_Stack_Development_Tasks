# Quote Generator with History

A full-stack web application built with **Python (Flask)**, **`requests`**, **SQLite**, and vanilla **HTML/CSS/JavaScript** that fetches random quotes from an external REST API and stores every viewed quote in a persistent database history.

## Features
- Fetches live random quotes on the backend using Python's `requests` library (DummyJSON Quotes API with automatic ZenQuotes API fallback)
- Automatically saves every fetched quote, author, API source, and timestamp into SQLite (`quotes.db`)
- Live "Recently Viewed History" list with IST timestamps, search, and All / Favourites filtering
- One-click Copy, Favourite toggle, and Delete controls without page reloads

## Project Structure
```text
task4-quote-generator/
├── app.py
├── requirements.txt
├── README.md
├── screenshot.png
└── templates/
    └── index.html
```

## API Endpoints
| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/` | Serves the Quote Generator frontend |
| `POST` | `/api/quotes/new` | Calls the external quote API, saves the result to SQLite, and returns it (`201 Created`) |
| `GET` | `/api/quotes/history` | Returns all saved quotes sorted newest first |
| `PATCH` | `/api/quotes/<id>/favorite` | Toggles favourite status on a saved quote |
| `DELETE` | `/api/quotes/<id>` | Deletes a quote from history |

## Setup & Run Locally
1. Navigate to the project folder:
   ```bash
   cd task4-quote-generator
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

## Screenshot
![Quote Generator App Screenshot](./screenshot.png)