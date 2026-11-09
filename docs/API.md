# API

FastAPI serves interactive documentation at `http://localhost:8000/docs` and its OpenAPI schema at `http://localhost:8000/openapi.json`. Protected requests use `Authorization: Bearer <Supabase access token>`. Application user IDs are UUIDs.

- `POST /api/questionnaire/submit?user_id=<uuid>` saves questionnaire answers and refreshes shared match rows.
- `POST /api/profile/update?user_id=<uuid>` saves profile details. A changed bio can refresh the stored lifestyle signals and affected scores when Claude enrichment is enabled.
- `POST /api/matches/calculate?user_id=<uuid>` recalculates the signed-in user's matches on demand.
- `GET /api/matches/<uuid>` returns saved matches sorted by compatibility score.
- `GET /api/matches/breakdown/<uuid>/<peer_uuid>` returns rule-based category points and the saved overall score when a match exists. The overall score can differ from the category total because the decision tree contributes to ranking.
- `GET /api/matches/explain/<uuid>/<peer_uuid>` optionally uses Claude to explain a saved match.
