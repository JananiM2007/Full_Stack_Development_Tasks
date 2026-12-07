# Coffee Rating Application

A full-stack coffee voting and review app built with **Python (Flask)**, **SQLite**, and vanilla **HTML/CSS/JavaScript**, featuring atomic database vote updates, real-time leaderboard sorting, leader highlighting, and 1–5 star tasting reviews.

## Features
- SQLite `items` table (`id`, `name`, `origin`, `notes`, `votes`) pre-seeded with 6 coffees on first launch
- Separate `reviews` table linked via foreign key to store 1–5 star ratings, reviewer names, comments, and timestamps
- Atomic SQL vote updates (`UPDATE items SET votes = votes + 1 WHERE id = ?`) so rapid repeated clicks are all accurately counted
- Live leaderboard sorted by votes (highest first) with vote-share progress bars and automatic leader highlighting
- Expandable reviews drawer on every coffee card showing average star ratings and IST timestamps
- Returns `404 Not Found` when voting or reviewing a non-existent item ID
- Persistent storage in `coffee.db` — votes and reviews are retained across server restarts

## Project Structure
```text
task3-coffee-rating-app/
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
| `GET` | `/` | Serves the Coffee Rating frontend |
| `GET` | `/items` | Returns all coffee items sorted by `votes DESC`, including average ratings and reviews |
| `POST` | `/items/<id>/vote` | Adds 1 vote atomically and returns the updated item (`404` if not found) |
| `POST` | `/items/<id>/reviews` | Adds a 1–5 star rating and comment to a coffee (`404` if not found) |

## Setup & Run Locally
1. Navigate to the project folder:
   ```bash
   cd task3-coffee-rating-app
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

## Verification Checks
- **Persistence:** Restart the Flask server and refresh the page — all votes and reviews remain saved in `coffee.db`.
- **404 Handling:** Test an invalid ID via `curl -i -X POST http://127.0.0.1:5000/items/999/vote` (returns `404 Not Found`).

## Screenshot
![Coffee Rating App Screenshot](./screenshot.png)