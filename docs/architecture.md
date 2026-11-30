# WealthIQ Architecture

```mermaid
flowchart TD
    RM[Relationship Manager]
    UI[React Dashboard]
    API[FastAPI]
    CACHE[Result Cache]
    ORCH[Research Orchestrator]
    SEARCH[Research Agent]
    TAVILY[Tavily Search]
    DOCS[Permitted Public Documents]
    EXTRACT[Extraction Agent]
    LLM[Gemini LLM]
    FOLLOW[Follow-up Query Planner]
    CALC[Deterministic Calculation]
    VERIFY[Evidence and Identity Verification]
    RANK[Ranking and RM Brief]
    DB[(MySQL)]
    COST[Cost and Runtime Logging]

    RM --> UI
    UI --> API
    API --> CACHE
    CACHE -->|Miss| ORCH
    CACHE -->|Hit| API
    ORCH --> SEARCH
    SEARCH --> TAVILY
    SEARCH --> DOCS
    SEARCH --> EXTRACT
    EXTRACT --> LLM
    EXTRACT --> FOLLOW
    FOLLOW --> CALC
    CALC --> VERIFY
    VERIFY --> RANK
    RANK --> DB
    ORCH --> COST
    COST --> DB
    DB --> API
```

## Agent contracts

| Agent | Input | Output | Execution |
|---|---|---|---|
| Research | Company and event | Ranked documents | Search API and code |
| Extraction | Document chunks | Candidate claims and quotations | LLM |
| Follow-up | Missing evidence | Bounded search proposals | LLM and code |
| Calculation | Supported financial fields | INR proceeds or unknown | Decimal arithmetic |
| Verification | Claims and documents | Evidence matches and uncertainty | Code |
| Ranking | Financial and verification results | Ranked records and RM briefs | Code |

The orchestrator executes the stages sequentially.
Missing evidence is preserved as uncertainty.

Follow-up queries are currently proposed rather
than recursively executed.

No agent framework is required for this sequential
workflow; ordinary Python keeps control flow explicit.
