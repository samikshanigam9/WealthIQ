<div align="center">

# ◈ WealthIQ
### Agentic Financial Intelligence

**From public disclosures to evidence-backed financial research.**

![Python](https://img.shields.io/badge/Python-3.11-173D4F?style=flat-square&logo=python&logoColor=white) ![FastAPI](https://img.shields.io/badge/FastAPI-Backend-087F70?style=flat-square&logo=fastapi&logoColor=white) ![React](https://img.shields.io/badge/React-Dashboard-173D4F?style=flat-square&logo=react) ![MySQL](https://img.shields.io/badge/MySQL-Persistence-C8A66A?style=flat-square&logo=mysql&logoColor=white) ![Gemini](https://img.shields.io/badge/Gemini-Research-087F70?style=flat-square)

[![Open workspace](https://img.shields.io/badge/Explore-WealthIQ%20Workspace-087F70?style=for-the-badge&logo=vercel&logoColor=white)](https://wealth-iq-roan.vercel.app/)

[Research workflow](#research-experience) · [Architecture](docs/architecture.md) · [Engineering decisions](docs/decision-log.md) · [Limitations](docs/whats-broken.md)

*Research prototype · Reviewer token required · Not investment advice*

</div>

## 🎬 Product walkthrough

[![Watch demo](https://img.shields.io/badge/Watch-Product%20Demonstration-C8A66A?style=for-the-badge&logo=googledrive&logoColor=white)](https://drive.google.com/file/d/1WZyImydM9R4ud5hNGqJgYypb9PC8eyuR/view?usp=sharing)

Original demonstration; Google Drive access permissions may apply.

## Application showcase

A guided tour of the actual WealthIQ interface. Eight screenshots from the actual application, arranged in the order of the research workflow.

### 01 · Workspace access

Token-protected entry for authorized reviewers.

<p align="center">
  <img src="screenshots/01-login-access-gate.png" width="900" alt="login access gate">
</p>

### 02 · Overview dashboard

Registered events, selected research runs, budget target and workflow overview.

<p align="center">
  <img src="screenshots/02-overview-dashboard.png" width="900" alt="overview dashboard">
</p>

### 03 · Event intake

Enter company, event type, name, optional date, source URL and context.

<p align="center">
  <img src="screenshots/03-event-research.png" width="900" alt="event research">
</p>

### 04 · Research workflow

Seven stages displayed before execution; pending is not a successful result.

<p align="center">
  <img src="screenshots/04-research-workflow.png" width="900" alt="research workflow">
</p>

### 05 · Research history

Previously registered events and their recorded status.

<p align="center">
  <img src="screenshots/05-research-history.png" width="900" alt="research history">
</p>

### 06 · Evidence review

A review-required record with unknown consideration and liquidity status; identifying text redacted.

<p align="center">
  <img src="screenshots/06-evidence-review.png" width="900" alt="evidence review">
</p>

### 07 · Cost analytics

One observed run: 7,594 input tokens, 316 output tokens, 45.659 seconds and five logged operations; zero logged API cost is not a total-cost guarantee.

<p align="center">
  <img src="screenshots/07-cost-analytics.png" width="900" alt="cost analytics">
</p>

### 08 · System connectivity

The captured UI reports FastAPI and MySQL connected; endpoint redacted.

<p align="center">
  <img src="screenshots/08-system-settings.png" width="900" alt="system settings">
</p>

## The idea

Financial disclosures contain valuable information, but finding and validating it takes time. WealthIQ explores how specialized AI stages and deterministic calculations can turn public financial documents into structured, auditable research for relationship managers.

## Research experience

| Stage | What WealthIQ does |
|---|---|
| 01 · Discover | Create a financial event and identify relevant public documents with Tavily |
| 02 · Extract | Use Gemini to extract candidate claims and supporting quotations |
| 03 · Investigate | Propose follow-up queries where evidence is incomplete |
| 04 · Calculate | Use deterministic Python arithmetic rather than trusting LLM-generated numbers |
| 05 · Verify | Match claims with evidence and preserve uncertainty |
| 06 · Prioritize | Rank supported candidates, produce research briefs and export CSV |
| 07 · Monitor | Track research cost, runtime and cached results |

## System at a glance

```mermaid
flowchart LR
 A[React workspace] --> B[FastAPI]
 B --> C[Research orchestrator]
 C --> D[Search and extraction]
 D --> E[Calculation and verification]
 E --> F[Ranking and briefs]
 F --> G[(MySQL)]
 G --> B
 C --> H[Cost and runtime logging]
 H --> G
```

[Explore the full architecture and agent contracts](docs/architecture.md).

## Application access

**[Open WealthIQ](https://wealth-iq-roan.vercel.app/)** — documented Vercel deployment. Access requires a separately shared reviewer token. Live backend functionality has not been independently verified here. Do not publish the token or API credentials.

## Engineering evidence

| Artifact | Explore |
|---|---|
| Backend | [FastAPI source](backend/main.py) |
| Frontend | [React workspace](frontend/) |
| Architecture | [System design](docs/architecture.md) |
| Trade-offs | [Decision log](docs/decision-log.md) |
| Evaluation | [Research outputs](outputs/) |
| Known gaps | [What's broken](docs/whats-broken.md) |

## Technology

Python 3.11 · FastAPI · SQLAlchemy · MySQL · Gemini via OpenAI-compatible API · Tavily · React · Vite · Docker · Railway · Vercel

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
