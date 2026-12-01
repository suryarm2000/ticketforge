# TicketForge

An event ticketing and seat booking platform. Attendees browse events and book seats, organizers create and manage their events, and admins see sales analytics.

The central guarantee: **a seat can never be sold twice**, even when many people try to book it at the same moment. Seat holds, database transactions and row locking enforce this.

## Features

**Available now**
- Events API: create, list, view, update and delete events
- Input validation (required fields, real calendar dates, positive prices) with clear error responses
- Interactive API documentation (Swagger UI)
- Automated API tests

**In progress / planned**
- PostgreSQL storage with schema migrations
- User accounts with login and roles (attendee, organizer, admin)
- Web frontend for browsing events, booking seats and managing events
- Booking engine: temporary seat holds that expire, concurrency-safe checkout
- Search, pagination and caching for event listings
- Background jobs for confirmation emails and hold expiry
- Live seat map updates

## Tech stack

| Layer | Technology |
|---|---|
| Frontend | React (Vite) |
| Backend | Python, FastAPI, Pydantic |
| Database | PostgreSQL, SQLAlchemy, Alembic |
| Infrastructure | Docker, Docker Compose, GitHub Actions |
| Planned | Redis, background task queue, WebSockets |

## API

| Method | Path | Description |
|---|---|---|
| `GET` | `/events` | List all events |
| `POST` | `/events` | Create an event (returns `201`) |
| `GET` | `/events/{event_id}` | Get one event (`404` if not found) |
| `PUT` | `/events/{event_id}` | Replace an event (`404` if not found) |
| `DELETE` | `/events/{event_id}` | Delete an event (returns `204`) |

Example request body for `POST` and `PUT`:

```json
{
  "title": "Indie Night Live",
  "venue": "Riverside Hall",
  "date": "2026-12-20",
  "price": 499.0
}
```

Full interactive docs are served at `/docs` when the server is running.

## Getting started

Requirements: Python 3.13+

```bash
cd backend
python -m venv .venv
.venv\Scripts\activate        # Windows
# source .venv/bin/activate   # macOS / Linux
pip install -r requirements.txt
copy .env.example .env           # then put your database password in .env
```

Run the API:

```bash
uvicorn main:app --reload
```

Then open http://127.0.0.1:8000/docs.

Run the tests (from `backend`):

```bash
pytest
```

## Project structure

```
backend/
  main.py           App entry point, registers routers
  schemas.py        Request/response models
  routers/
    events.py       Events endpoints
  test_events.py    API tests
```
