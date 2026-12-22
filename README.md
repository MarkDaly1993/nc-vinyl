# NC Vinyl API

The backend for the vinyl collection app. It's a [FastAPI](https://fastapi.tiangolo.com) service with a PostgreSQL database that handles user accounts, record collections, a feed and a map of collectors. Record data and barcode lookups come from the [Discogs API](https://www.discogs.com/developers).

The mobile app that uses this API lives here: [vinyl-app-fe](https://github.com/EvieWillems/vinyl-app-fe).

## Tech stack

- Python and [FastAPI](https://fastapi.tiangolo.com), served with Uvicorn
- PostgreSQL, accessed with `psycopg`
- JWT authentication (`PyJWT`) and `bcrypt` password hashing
- [Discogs API](https://www.discogs.com/developers) for record data and barcode search
- `geopy` (Nominatim) to turn addresses into map coordinates
- `pytest` for tests

## Before you start

You need:

- **Python 3.12 or newer**
- **PostgreSQL**, running, with the `psql` command available. Your Postgres user must be allowed to create and drop databases.
- A **Discogs account** with API credentials
- An internet connection, for Discogs and for looking up addresses

### Getting Discogs credentials

1. Log in to Discogs and open **Settings → Developers**.
2. Create an application and copy its **consumer key** and **consumer secret**.
3. Choose a user agent string, e.g. `nc-vinyl/1.0`.

## Setup

1. Clone the repo:

   ```bash
   git clone https://github.com/MarkDaly1993/nc-vinyl.git
   cd nc-vinyl
   ```

2. Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   source .venv/bin/activate
   ```

   On Windows PowerShell:

   ```powershell
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   ```

3. Install the dependencies:

   ```bash
   pip install -r requirements.txt
   ```

## Database setup

Create the development and test databases:

```bash
psql -d postgres -f db/setup.sql
```

> `db/setup.sql` **drops** `vinyl_database` and `vinyl_database_test` before creating them, so any data in them is deleted. On a first run, `DROP DATABASE` prints "does not exist" errors. That's expected.

## Environment variables

Settings are read from `.env.development` and `.env.test`. Git ignores both, so create them from the template:

```bash
cp .env.example .env.development
cp .env.example .env.test
```

On Windows PowerShell:

```powershell
Copy-Item .env.example .env.development
Copy-Item .env.example .env.test
```

Generate a secret for signing tokens:

```bash
python -c "import secrets; print(secrets.token_urlsafe(32))"
```

Then fill in `.env.development`:

```
PGHOST=localhost
PGPORT=5432
PGDATABASE=vinyl_database
PGUSER=<your-postgres-user>
PGPASSWORD=<your-password>
DISCOGSKEY=<your-discogs-key>
DISCOGSSECRET=<your-discogs-secret>
DISCOGSUSERAGENT=<your-user-agent>
JWT_SECRET=<the-secret-you-generated>
GEOPYUSERAGENT=<an app name and your email>
```

| Variable | Used for |
|---|---|
| `PGHOST`, `PGPORT`, `PGUSER`, `PGPASSWORD` | Connecting to PostgreSQL |
| `PGDATABASE` | Which database to use (required) |
| `DISCOGSKEY`, `DISCOGSSECRET`, `DISCOGSUSERAGENT` | Calling the Discogs API |
| `JWT_SECRET` | Signing and checking login tokens (required) |
| `GEOPYUSERAGENT` | Identifying you to Nominatim when seeding, e.g. `nc-vinyl/1.0 (you@example.com)` |

`.env.test` takes the same values, except:

```
PGDATABASE=vinyl_database_test
```

## Seeding the database

```bash
python -m db.seed
```

This drops and recreates the `users` and `users_record_collections` tables in the development database, then fills them from `db/data/users.json` and `db/data/users_record_collections.json`. Each user's address is looked up with Nominatim, so it takes a moment.

The seeded users' emails and passwords are in `db/data/users.json`. Use one to log in.

## Running the API

From the project root:

```bash
uvicorn main:app --reload
```

The API runs at `http://127.0.0.1:8000`, with interactive documentation at `http://127.0.0.1:8000/docs`.

## Connecting to the frontend

To reach the API from a real phone, the server has to accept connections from your network:

```bash
uvicorn main:app --host 0.0.0.0 --port 8000
```

Find your computer's local IP address:

- Windows: run `ipconfig` and look for the IPv4 address under your Wi-Fi adapter
- macOS: `ipconfig getifaddr en0` (or `en1`)
- Linux: `hostname -I`

In the frontend's `.env`, set `EXPO_PUBLIC_API_URL` to `http://<your-ip>:8000`, and put the phone on the same Wi-Fi network. See the [frontend README](https://github.com/EvieWillems/vinyl-app-fe) for details.

## Authentication

Register, then log in to get a token. Registering does not log you in. Send the token on protected requests:

```
Authorization: Bearer <token>
```

Tokens expire after **1 hour**. On endpoints where auth is required, a missing or invalid token returns `401`. Where it's optional, you can leave the token out, but an invalid or expired one returns `401`.

## Endpoints

| Method | Path | Auth | Body | Description |
|---|---|---|---|---|
| `POST` | `/api/auth/register` | none | `name`, `email`, `username`, `password`, `address`, `is_public` | Create an account |
| `POST` | `/api/auth/login` | none | `email`, `password` | Get a token |
| `GET` | `/api/me` | required | | Your ID, username, email and privacy setting |
| `PATCH` | `/api/me/privacy` | required | `is_public` | Make your collection public or private |
| `POST` | `/api/me/collection` | required | `record_id` | Add a Discogs release to your collection |
| `GET` | `/api/users` | none | | List users |
| `GET` | `/api/users/{user_id}` | none | | Get one user |
| `GET` | `/api/users/{id}/collection` | optional | | A user's collection. A private one is only visible to its owner |
| `GET` | `/api/feed` | none | | The 5 latest additions to public collections |
| `GET` | `/api/map` | optional | | Up to 21 users: the closest public ones, including you if logged in |
| `GET` | `/api/records/{record_id}` | none | | Details and tracklist of a Discogs release |
| `GET` | `/api/barcode/{barcode}` | none | | Releases matching a barcode (at least 8 digits) |

Without a token, the map picks the users closest to Greenwich.

### Errors

A request that fails validation, such as a wrongly typed value, returns `400`:

```json
{ "code": "400", "message": "Invalid Entry" }
```

An address that can't be found at registration returns `404`:

```json
{ "code": 404, "message": "address could not be located" }
```

Most other errors use FastAPI's `detail` field. It is usually a message string. For token errors and an unknown logged-in user, it is an object with `code` and `message`.

## Running the tests

With the databases created and `.env.test` filled in:

```bash
pytest
```

The tests set `ENV=test` themselves and reseed the test database before every test, so never point `.env.test` at your development database. The seeded test users are generated with fixed coordinates.

The tests call the real Discogs API, and the registration tests call Nominatim, so you need your credentials and an internet connection.

## Project structure

```
main.py             App setup, routers and error handling
routes/             Endpoints
models/             User database queries
custom_types/       Pydantic models for users and records
exceptions.py       Custom exceptions
db/
├── connection.py   Database connection
├── seed.py         Creates tables and seeds data
├── setup.sql       Creates the dev and test databases
└── data/           Seed data (JSON)
utils/              Auth (JWT), config and password hashing
tests/              pytest tests
```

## Troubleshooting

- **`JWT_SECRET NOT FOUND`**: add `JWT_SECRET` to your `.env` file.
- **`PGDATABASE has not been set`**: the `.env` file is missing or incomplete, or you ran the command outside the project root.
- **Connection refused or authentication failed**: check that PostgreSQL is running and that `PGUSER`, `PGPASSWORD`, `PGHOST` and `PGPORT` are right.
- **`permission denied to create database`**: run `setup.sql` with a user that can, e.g. `psql -U postgres -d postgres -f db/setup.sql`.
- **Record or barcode requests fail with `500` or `502`**: check your three `DISCOGS` variables.
- **The phone can't reach the API**: use `--host 0.0.0.0` and your computer's IP, and check your firewall allows port 8000.
- **Seeding fails**: check `GEOPYUSERAGENT` is set and you're online.
- **PowerShell says running scripts is disabled**: run `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`, then activate again.
