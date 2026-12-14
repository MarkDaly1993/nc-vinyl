# nc-vinyl

<<<<<<< HEAD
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
```

**`.env.test`** TO FILL IN

```
PGDATABASE=test_nc_plus_one
JWT_SECRET_KEY=<a random string of at least 32 characters>
```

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

=======
# Connecting the app to the backend:

Start the backend from the project root:
uvicorn app.main:app --host 0.0.0.0 --port 8000
Change app.main:app if your FastAPI file is in a different place.
>>>>>>> 5d9785c664cfba72cf8441b3bc4dbde2dd0d1ce9
Find your computer’s LAN IP:
macOS: ipconfig getifaddr en0 (or en1)
Windows: ipconfig, then look for the IPv4 address under Wi-Fi
Linux: hostname -I

<<<<<<< HEAD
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
=======
Create a .env file in the Expo project and set the backend URL:
EXPO_PUBLIC_API_URL=http://<your-ip>:8000
Use 127.0.0.1 only for the iOS simulator on the same machine. Physical phones need your computer’s LAN IP.
Restart Expo with a clean cache:
npx expo start -c
Check the backend is reachable. On the phone, open a browser at http://<your-ip>:8000/docs. If the FastAPI docs load, the connection works.

Troubleshooting

Phone and computer must be on the same Wi-Fi network.
Windows: set the Wi-Fi network to Private, and allow Python through the firewall if prompted.
Linux: if ufw is active, allow the port with sudo ufw allow 8000/tcp.
Use --host 0.0.0.0, not 127.0.0.1, when starting uvicorn.
>>>>>>> 5d9785c664cfba72cf8441b3bc4dbde2dd0d1ce9
