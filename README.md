# Learning Log

A small learning project: an API built with FastAPI that validates contact-form
submissions with Pydantic and saves them to PostgreSQL (running in Docker)
using SQLAlchemy.

- `POST /contact`: validates name, email and message, and saves them to the database
- `GET /hello`: simple test endpoint

## Starting point (18 Dec 2026)

**Python:** I know the syntax and have used most data structures (lists, dicts, sets) and classes.

**Java / C++:** Java is my main language. I'm comfortable with OOP: classes, inheritance and interfaces, in both Java and C++. My projects so far have been course assignments (SPL, Data Structures), nothing bigger.

**SQL:** I've used SELECT, JOIN, WHERE, GROUP BY, INSERT/UPDATE/DELETE and CREATE TABLE, but it was a while ago and I'm rusty.

**Git:** I can commit, push and pull. I haven't used branches.

## Goals by March 2027
- Write Python comfortably, including files, packages and small programs built from scratch.
- Write SQL queries without having to look things up.
- Use Git day to day, including branches.
- Feel at home in the terminal.
- Build and deploy a complete API with tests.
  
## Contact form API

A small backend that receives a contact form, checks the data, and saves it to a PostgreSQL database.

**Built with:** Python, FastAPI, Pydantic, SQLAlchemy, PostgreSQL, Docker

### How to run it (Windows PowerShell)

Docker must be running before you start the app.

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
docker run --name pg -e POSTGRES_PASSWORD=dev -p 5432:5432 -d postgres:16
uvicorn main:app --reload
```

If the `pg` container already exists, use `docker start pg` instead of `docker run`.

Then open http://127.0.0.1:8000/docs to try it.

### Endpoints

| Method | Path | What it does |
|---|---|---|
| GET | `/hello` | Returns a greeting |
| POST | `/contact` | Checks the form and saves it to the database |

Example body for `/contact`:

```json
{
  "name": "Dana",
  "email": "dana@example.com",
  "message": "I would like a quote"
}
```

Example response: `{"saved": true, "id": 1}`

If a field is missing, the API returns a 422 error and saves nothing.

### What I learned

- How Pydantic checks incoming data
- How to save data to PostgreSQL with SQLAlchemy
- The app can't start if the database isn't running

### Next steps

- Check that the email address is valid
- Move the database settings to a `.env` file
