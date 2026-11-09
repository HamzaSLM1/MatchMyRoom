# MatchMyRoom

MatchMyRoom helps McGill and Concordia students find compatible roommates in Montréal. Students complete a housing and lifestyle questionnaire, browse ranked matches, and connect through likes and messaging.

## Stack

| Layer | Technologies |
| --- | --- |
| Frontend | React, Vite, CSS |
| API | Python, FastAPI, Pydantic |
| Compatibility ranking | scikit-learn decision tree, optional Claude API structured outputs |
| Data | PostgreSQL, SQLAlchemy, Alembic |
| Authentication and photos | Supabase Auth, Cloudinary |
| Local containers and CI | Docker Compose, Nginx, GitHub Actions |

## How matching works

1. FastAPI stores questionnaire responses in PostgreSQL. The scorer uses housing, budget, location, gender, lifestyle and pet answers to calculate a base score. Housing exclusions apply before ranking. Eligible pairs have a base score above 50 or the same explicitly stated gender and a positive base score.
2. A scikit-learn decision tree reranks eligible pairs using agreement across structured questionnaire fields. The final score is 85% base score and 15% model score when at least two model fields are comparable. Training uses reproducible synthetic preference pairs and rule-derived labels. The resulting score is a ranking signal with no calibration against real roommate outcomes.
3. With bio enrichment enabled, a bio edit sends the bio text to Claude. Structured output supplies validated lifestyle codes for unanswered model fields. The application stores those signals alongside the current bio and reuses them during ranking. An unavailable or invalid response leaves the model using questionnaire answers. Clearing the bio removes its signals.
4. SQLAlchemy reads candidates in batches and updates shared match rows in PostgreSQL. A transaction lock serializes recalculations so concurrent edits cannot write conflicting scores for the same pair. The match endpoint reads those rows in score order. Questionnaire submissions and scoring-relevant bio edits trigger recalculation. Existing scores refresh when a participant resubmits the questionnaire or calls the calculate endpoint.

The optional Claude explanation endpoint describes an existing match. The [API guide](docs/API.md) explains the score breakdown and matching endpoints.

## Run locally

Use Python 3.11, Node.js 20+, PostgreSQL and a Supabase project, or use Docker Compose for the application and database. Supabase Auth handles sign-in and issues JWTs. Cloudinary is optional for profile pictures.

See [setup](docs/SETUP.md) for environment variables and Docker instructions, and [testing](docs/TESTING_GUIDE.md) for checks. The API, matching code and migrations live in [backend](backend/), and the React app lives in [frontend](frontend/).
