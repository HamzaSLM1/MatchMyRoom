# Local setup

Use a Supabase project with an ES256 JWT signing key and email/password sign-in. In its authentication settings, configure the site URL for the frontend you are running. Accounts use supported McGill or Concordia email addresses.

From the repository root, copy the environment templates.

```bash
cp .env.example .env
cp frontend/.env.example frontend/.env
```

Set `SUPABASE_URL` in the root `.env` and `VITE_SUPABASE_URL` in `frontend/.env` to the same Supabase project URL. Set `VITE_SUPABASE_ANON_KEY` in both files to the project's public anon key. The backend uses the Supabase JWKS to verify access tokens and creates the application user in PostgreSQL at sign-in via `POST /api/auth/sync-user`.

## Docker Compose

Set the `POSTGRES_*` values in the root `.env` and run `docker compose up --build`. Compose starts PostgreSQL 15, the FastAPI backend and the Nginx-served frontend. It builds Supabase's public settings into the frontend and proxies `/api/` to FastAPI. For API requests to port 8000 from the Docker frontend, include `http://localhost` in `ALLOWED_ORIGINS`.

Open `http://localhost` for the frontend and `http://localhost:8000/docs` for the API. Compose persists PostgreSQL data in the `pgdata` volume and supplies the backend's database URL. The backend applies Alembic migrations at startup.

## Run the services directly

Set `DATABASE_URL` to a dedicated PostgreSQL development database in the root `.env`. Include `http://localhost:3000` in `ALLOWED_ORIGINS`.

```bash
python3.11 -m venv .venv
.venv/bin/pip install -r backend/requirements.txt
.venv/bin/python -m uvicorn app.main:app --app-dir backend --reload
```

In a second terminal, run:

```bash
cd frontend
npm ci
npm run dev
```

Vite serves the app at `http://localhost:3000` and proxies relative `/api` requests to port 8000. Leave `VITE_API_URL` unset to use that proxy.

## Optional integrations

- Set `ANTHROPIC_API_KEY` in the backend environment for match explanations. Set `ANTHROPIC_BIO_SIGNALS=1` to also send changed bio text to Claude and store the returned lifestyle codes. `ANTHROPIC_MODEL` defaults to `claude-sonnet-5`. Existing bios are processed when edited.
- Set `MMR_EXPERIMENTAL_MATCHER=0` to use base scores for newly calculated matches. Recalculate saved matches after changing scoring configuration to refresh their stored scores.
- See [Cloudinary setup](CLOUDINARY_SETUP.md) for photos and [email setup](EMAIL_SETUP.md) for app notifications.

`backend/supabase_schema.sql` defines an optional signup trigger for setups that host application tables in the same Supabase database as `auth.users`. Apply it there only after Alembic has created `public.users`. With standalone PostgreSQL, the sign-in sync endpoint creates application profiles.
