# Full-Stack Development Tasks

A collection of 5 full-stack web applications built with **Python (Flask)**, **SQLite**, and **HTML/CSS/JavaScript**, covering request-response flows, database persistence, external API integration, and UI state synchronization.

## Projects Overview

| Task ID | Project | Core Focus | Status |
| :--- | :--- | :--- | :--- |
| **Task 1** | [Quick Note Application](./task1-quick-note-app) | Single-page request-response flow & basic database storage | Completed |
| **Task 2** | [User Profile Card Generator](./task2-profile-card-generator) | Handling `POST` requests & passing data between backend and UI | Completed |
| **Task 3** | [Coffee Rating Application](./task3-coffee-rating-app) | Database updates (`UPDATE`) & backend voting logic | Completed |
| **Task 4** | [Quote Generator with History](./task4-quote-generator) | External API integration & saving fetched data to a database | Upcoming |
| **Task 5** | [Team Availability Tracker](./task5-team-availability-tracker) | Conditional rendering & boolean state synchronization | Upcoming |

---

## Repository Structure

```text
fullstack-tasks/
├── .gitignore
├── README.md
├── task1-quick-note-app/            # SPA for creating, editing, pinning & storing notes
├── task2-profile-card-generator/    # Form-based profile card generator (Name, Bio, Image URL)
├── task3-coffee-rating-app/         # Interactive coffee list with live database vote counts
├── task4-quote-generator/           # Random quote fetcher via external API + saved history
└── task5-team-availability-tracker/ # Team dashboard with live Available/Busy status toggles
```

---

## Tech Stack

- **Backend:** Python, Flask
- **Database:** SQLite
- **Frontend:** HTML5, CSS3, Vanilla JavaScript (`fetch` API)
- **Integrations:** REST APIs (for Task 4)

---

## How to Run Any Task Locally

1. Clone this repository:
   ```bash
   git clone [https://github.com/JananiM2007/Full_Stack_Development_Tasks.git](https://github.com/JananiM2007/Full_Stack_Development_Taskss.git)
   cd fullstack-tasks
   ```
2. Navigate into the task folder you want to run (for example, Task 1):
   ```bash
   cd task1-quick-note-app
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Start the Flask server:
   ```bash
   python app.py
   ```
5. Open `http://127.0.0.1:5000` in your browser.
