# WealthIQ

An agentic financial intelligence prototype built
for the Klypup Forward Deployed Engineer assignment.

## Objective

Identify potential wealth-management prospects
from public Indian financial transaction disclosures,
with supporting evidence and explicit uncertainty.

## Technology

- Python 3.11
- FastAPI
- SQLAlchemy and MySQL
- Gemini through an OpenAI-compatible API
- Tavily Search
- React and Vite
- Docker, Railway and Vercel

## Local setup

Create a Python virtual environment:

    python3 -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt

Create a local MySQL database and configure .env
using .env.example as a reference.

Required configuration includes:

    DATABASE_URL
    LLM_API_KEY
    LLM_MODEL
    LLM_BASE_URL
    SEARCH_API_KEY

Never commit API keys or database passwords.

Configure verified provider pricing before enabling
live research. The current execution guard supports
confirmed free-tier pricing only.

Start the backend:

    python -m uvicorn backend.main:app --port 8001

Start the frontend in a second terminal:

    cd frontend
    npm install
    npm run dev -- --port 5173

Open http://localhost:5173.

## Tests

    python -m pytest -q

## Research workflow

1. Create a financial event.
2. Initialize a research run.
3. Execute research.
4. Inspect candidate records and documentary evidence.
5. Review cost analytics and export the CSV.

## Evaluation events

- Paras Healthcare IPO.
- PVR INOX share buyback.
- Granules India promoter stake sale.

See outputs/ for actual research execution results.
Failed and partial results are retained transparently.

## Deployment

Frontend:
https://wealth-iq-roan.vercel.app/

Reviewer access requires a separately shared
workspace token.

## Documentation

- docs/part-a.md
- docs/part-c.md
- docs/architecture.md
- docs/decision-log.md
- docs/whats-broken.md

## Limitations

Document access, financial extraction, identity
resolution and semantic verification are incomplete.

Reported amounts are not confirmed personal net wealth.
Unknown values are retained rather than fabricated.

The shared-token authentication mechanism is intended
for a limited reviewer demonstration.

Only permitted public financial sources should be used.
Personal contact information is excluded.
