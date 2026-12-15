# nc-vinyl

## Setup

1. Fork and clone this repository
2. Create and activate a virtual environment:
   ```bash
   python -m venv .venv
   source .venv/bin/activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Database Setup

Create the development and test databases:

```bash
psql -d postgres -f db/setup.sql
```

## Environment Variables

Create two files in the root of the project. They are listed in `.gitignore`, so you must create them yourself after cloning.

**`.env.development`**

```
PGDATABASE=vinyl_database
PGPASSWORD=<your-password> ** only if password needed
DISCOGSKEY=<your-key>
DISCOGSSECRET=<your-secret>
DISCOGSUSERAGENT=<your-user-agent>
```

**`.env.test`** TO FILL IN

```
PGDATABASE=vinyl_database_test
PGPASSWORD=<your-password> ** only if password needed
DISCOGSKEY=<your-key>
DISCOGSSECRET=<your-secret>
DISCOGSUSERAGENT=<your-user-agent>
```

To create a JWT_SECRET run this line in the terminal: 
python3 -c "import secrets; print(secrets.token_urlsafe(32))"

## Seeding the Development Database

```bash
ENV=development python -m db.seed
```

## Running the API

```bash
ENV=development uvicorn app.main:app --reload
```

The API runs at `http://127.0.0.1:8000`. Interactive documentation is available at `http://127.0.0.1:8000/docs`.

## Connecting the backend to the frontend

Start the backend from the project root:
uvicorn app.main:app --host 0.0.0.0 --port 8000

Change app.main:app if your FastAPI file is in a different place.

Find your computer’s LAN IP:
macOS: ipconfig getifaddr en0 (or en1)
Windows: ipconfig, then look for the IPv4 address under Wi-Fi
Linux: hostname -I

## Authentication

## Endpoints

| Method | Path                 | Description         | Auth |
| ------ | -------------------- | ------------------- | ---- |
| POST   | `/api/auth/register` | Register a new user | No   |

## Error Format

## Running the Tests

Tests use the test database, which is reset with fresh data from `db/data/test/` before every test. The tests set `ENV=test` automatically.

```bash
pytest
```
