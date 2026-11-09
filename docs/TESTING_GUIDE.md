# Testing

From the repository root, install the backend test dependencies and run pytest.

```bash
.venv/bin/pip install -r backend/requirements.txt -r backend/requirements-test.txt
.venv/bin/python -m pytest tests/ -q
```

The application tests use in-memory SQLite and mock Supabase token verification. The structured scoring test mocks the Claude API and exercises both the real scikit-learn model and saved match scores. For the PostgreSQL migration tests, set `TEST_POSTGRES_URL` to a disposable local PostgreSQL cluster with permission to create and drop databases. The suite skips those tests when the variable is unset.

For frontend checks, run:

```bash
cd frontend
npm ci
npm run lint
npm run build
```

GitHub Actions runs pytest, frontend lint and the frontend build on pull requests and pushes to `main`.
