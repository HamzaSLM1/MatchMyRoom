# Working on MatchMyRoom

See [README.md](README.md) for the matching pipeline and [local setup](docs/SETUP.md) for configuration. Run the checks in [testing](docs/TESTING_GUIDE.md) after backend or frontend changes.

Use a disposable PostgreSQL database for migration testing. The app applies Alembic migrations at startup. Keep user IDs as UUIDs from Supabase Auth through the FastAPI and SQLAlchemy layers.
