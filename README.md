# NC Vinyl API

The backend for the vinyl collection app. It's a [FastAPI](https://fastapi.tiangolo.com) service with a PostgreSQL database that handles user accounts, record collections, a feed and a map of collectors. Record details and barcode lookups come from the [Discogs API](https://www.discogs.com/developers).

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
- **PostgreSQL**, running locally, with the `psql` command available. The Postgres user you connect as must be allowed to create and drop databases.
- A free **Discogs account** with API credentials (see below)
- An internet connection, for Discogs and for geocoding the seeded users' addresses

### Getting Discogs credentials

1. Log in to Discogs and open **Settings → Developers**.
2. Create an application and copy its **consumer key** and **consumer secret**.
3. Choose a user agent string, e.g. `nc-vinyl/1.0`. Discogs asks every client to identify itself.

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

   If PowerShell refuses to run the activate script, see [Troubleshooting](#troubleshooting).

3. Install the dependencies:

   ```bash
   pip install -r requirements.txt
   ```

## Database setup

Create the development and test databases:

```bash
psql -d postgres -f db/setup.sql
```

> `db/setup.sql` **drops** `vinyl_database` and `vinyl_database_test` before creating them, so any data in databases with those names is deleted. On a first run, `DROP DATABASE` prints "does not exist" errors. That is expected, and the databases are still created.

## Environment variables

The app reads its settings from files named `.env.<ENV>`. They are listed in `.gitignore`, so you have to create them yourself. Copy the template, then fill it in:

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

**`.env.development`**

```
PGHOST=localhost
PGPORT=5432
PGDATABASE=vinyl_database
PGUSER=<your-postgres-user>
PGPASSWORD=<your-password>      # only if your setup needs one
DISCOGSKEY=<your-discogs-key>
DISCOGSSECRET=<your-discogs-secret>
DISCOGSUSERAGENT=<your-user-agent>
JWT_SECRET=<the-secret-you-generated>
```

Write each value directly after the `=`, with no spaces around it and no quotes. Remove the `# ...` comment before saving, since some parsers keep it as part of the value.

**`.env.test`** has the same variables, but points at the test database:

```
PGDATABASE=vinyl_database_test
```

Use the same values as above for everything else, including `JWT_SECRET`.

## Seeding the database

```bash
python -m db.seed
```

This creates the `users` and `users_record_collections` tables and fills them from the JSON files in `db/data/`. It uses the development database unless `ENV=test` is set.

Seeding looks up each user's address with Nominatim, so it needs an internet connection and takes a moment. Re-running it **wipes and recreates** both tables.

The seeded users' emails and plain-text passwords are in `db/data/users.json`. Use one of them to log in when you try the API.

## Running the API

```bash
uvicorn main:app --reload
```

The API runs at `http://127.0.0.1:8000`. Interactive documentation is at `http://127.0.0.1:8000/docs`. Run the command from the project root.

## Connecting to the frontend

To use the API from the mobile app on a real phone, the server must accept connections from your network, not only from your own computer:

```bash
uvicorn main:app --host 0.0.0.0 --port 8000
```

Then find your computer's local IP address:

- Windows: run `ipconfig` and look for the IPv4 address under your Wi-Fi adapter
- macOS: `ipconfig getifaddr en0` (or `en1`)
- Linux: `hostname -I`

In the frontend project, set `EXPO_PUBLIC_API_URL` in its `.env` to `http://<your-ip>:8000`, and make sure the phone is on the same Wi-Fi network. See the [frontend README](https://github.com/EvieWillems/vinyl-app-fe) for details.

> The server runs with `debug=True` and allows requests from any origin. That suits local development, but is not a production configuration.

## Authentication

Register, then log in to get a JWT. Registering returns `201` but does not log you in. Send the token on protected requests:

```
Authorization: Bearer <token>
```

For example:

```bash
curl http://127.0.0.1:8000/api/me -H "Authorization: Bearer <token>"
```

Tokens expire after **1 hour**. A missing or invalid token on a protected endpoint returns `401`. On endpoints marked "optional" below, leaving the token out is fine, but sending an invalid or expired one also returns `401`.

## Endpoints

All routes are under `/api`. The full request and response shapes are in the interactive docs at `/docs`.

| Method | Path | Auth | Description |
|---|---|---|---|
| `POST` | `/api/auth/register` | none | Create an account |
| `POST` | `/api/auth/login` | none | Log in and receive a token |
| `GET` | `/api/me` | required | The logged-in user's profile |
| `PATCH` | `/api/me/privacy` | required | Make your collection public or private |
| `POST` | `/api/me/collection` | required | Add a record to your collection |
| `GET` | `/api/users` | none | List users |
| `GET` | `/api/users/{user_id}` | none | Get one user |
| `GET` | `/api/users/{id}/collection` | optional | A user's collection (private collections are only visible to their owner) |
| `GET` | `/api/feed` | none | Recent additions to collections |
| `GET` | `/api/map` | optional | Nearby public users for the map |
| `GET` | `/api/records/{record_id}` | none | Details of a record (from Discogs) |
| `GET` | `/api/barcode/{barcode}` | none | Look up records by barcode (more than 7 digits) |

### Errors

Invalid request bodies or parameters return `400` with:

```json
{ "code": "400", "message": "Invalid Entry" }
```

Other errors raised by the routes, such as a missing user (`404`) or an invalid user ID (`400`), use FastAPI's default shape: `{ "detail": "<message>" }`.

## Running the tests

Make sure the test database exists (see [Database setup](#database-setup)) and `.env.test` is filled in, then:

```bash
pytest
```

The tests set `ENV=test` themselves and reseed the test database before every test, so never point `.env.test` at your development database. The test seed uses generated users with fixed coordinates, so the tests don't need Nominatim.

## Project structure

```
main.py             App setup, routers and error handling
routes/             One file per endpoint
models/             Database queries
custom_types/       Pydantic models for users and records
exceptions.py       Custom exceptions
db/
├── connection.py   Database connection
├── seed.py         Creates tables and seeds data
├── setup.sql       Creates the dev and test databases
└── data/           Seed data (JSON)
utils/              Auth (JWT), config and password hashing
tests/              pytest test suite
```

## Troubleshooting

- **`JWT_SECRET NOT FOUND`**: add `JWT_SECRET` to `.env.development` (and `.env.test` for tests).
- **`PGDATABASE has not been set`**: the `.env.<ENV>` file is missing or empty, or you started the app from a different folder. Run everything from the project root.
- **Connection refused / authentication failed**: check that PostgreSQL is running and that `PGUSER`, `PGPASSWORD`, `PGHOST` and `PGPORT` are right.
- **`permission denied to create database`** when running `setup.sql`: connect with a Postgres user that can create databases, e.g. `psql -U postgres -d postgres -f db/setup.sql`.
- **Discogs errors (`401` or `502`)**: check `DISCOGSKEY`, `DISCOGSSECRET` and `DISCOGSUSERAGENT`.
- **The phone can't reach the API**: start Uvicorn with `--host 0.0.0.0`, use your computer's IP (not `localhost`), and check that your firewall allows port 8000.
- **Seeding fails or hangs**: it geocodes addresses online. Check your connection and try again, since Nominatim limits how fast it can be queried.
- **PowerShell says running scripts is disabled** when activating the virtual environment: run `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`, then activate again.