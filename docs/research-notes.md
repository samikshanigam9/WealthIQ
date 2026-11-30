# Affluense — Product Research

Project: WealthIQ
Assignment: Klypup FDE
Research Date: 26 November 2026

## 1. Research Objective

Understand Affluense's publicly documented
features and reverse-engineer its probable
technical architecture.

## 2. Primary Source

https://www.affluense.ai/

## 3. Claim Classification

- Observed: Explicitly stated by a public source.
- Inferred: Derived from an observed fact.
- Guess: Plausible but unverified assumption.

## 4. Product Features
### O1 — Live Feed
Classification: Observed

Monitors financial events such as IPOs, ESOPs,
acquisitions and funding rounds.

Source: https://www.affluense.ai/

### O2 — Deep Research
Classification: Observed

Builds enriched profiles covering professional,
financial, personal and social information.

Source: https://www.affluense.ai/

### O3 — Discover Affluents
Classification: Observed

Provides filtering by wealth indicators and
company affiliation.

Source: https://www.affluense.ai/

### O4 — Network Graph
Classification: Observed

Identifies potential introduction paths through
existing professional relationships.

Source: https://www.affluense.ai/hni-prospecting-tool

### O5 — Data Verification
Classification: Observed

The company states that it uses AI-assisted
research and cross-checks information across
multiple sources.

Source: https://www.affluense.ai/

Note: These are publicly advertised capabilities,
not independently verified performance claims.

## 5. Data Sources
### O6 — Regulatory and Exchange Sources
Classification: Observed

Affluense reports using Indian public filings,
regulatory disclosures, stock exchange notices
and company announcements.

Source:
https://www.affluense.ai/blog/how-affluense-ai-identifies-hni-prospects

### O7 — Event-Specific Data Sources
Classification: Observed

- IPO: Exchange filings and RHP documents.
- ESOP buybacks: Company announcements and news.
- Funding rounds: MCA filings and press releases.
- M&A: Exchange filings and deal announcements.
- Secondary sales: Regulatory disclosures.

Source:
https://www.affluense.ai/hni-clients-india

### O8 — Data Limitations
Classification: Observed

Public information coverage varies between
individuals. Source verification does not mean
that financial information has been audited.

Source:
https://www.affluense.ai/blog/how-affluense-ai-identifies-hni-prospects

### I1 — Continuous Data Ingestion
Classification: Inferred
Derived from: O1, O6 and O7

Live event monitoring requires a recurring
mechanism for discovering, processing and
updating financial disclosures.

### G1 — Ingestion Implementation
Classification: Guess

Affluense may use scheduled workers, APIs,
document parsers and event-processing queues.

The actual implementation is not confirmed.

### Proposed Sources for WealthIQ

1. SEBI: https://www.sebi.gov.in/
2. NSE: https://www.nseindia.com/
3. BSE: https://www.bseindia.com/
4. Official company announcements.
5. Credible publicly available financial news.

### Data Collection Restrictions

- Public and permitted sources only.
- No prohibited scraping.
- No personal contact information.
- No paid databases required.
- Preserve source URLs and publication dates.
- Do not invent missing financial information.

## 6. Probable Architecture
### I2 — Document Processing
Classification: Inferred
Derived from: O1, O6, O7

Financial disclosures must be converted into
usable structured information.

Possible implementation:
PDF parsing, text extraction, normalisation
and document metadata management.

### G2 — AI-Based Event Extraction
Classification: Guess

An LLM may classify financial events and extract
names, roles, transaction dates, share quantities
and other relevant facts from documents.

### I3 — Entity Resolution
Classification: Inferred
Derived from: O2, O5

Consolidated profiles require a mechanism for
matching individuals across different sources.

Possible implementation:
Name normalisation, contextual matching and
duplicate detection.

### G3 — Financial Calculation Engine
Classification: Guess

Event-specific rules may calculate estimated
transaction proceeds using disclosed quantities,
prices and ownership information.

Deterministic code is preferable to LLM arithmetic.

### I4 — Evidence Verification
Classification: Inferred
Derived from: O5, O8

The advertised cross-source verification suggests
a mechanism for checking claims against multiple
public records and identifying inconsistencies.

### I5 — Profile Storage and Indexing
Classification: Inferred
Derived from: O2, O3, O4

Searchable profiles require structured
representations of individuals, companies,
financial events and relationships.

The database technology is unknown.

### G4 — Human Review
Classification: Guess

Human analysts may review uncertain identities,
conflicting financial disclosures and unsupported
estimates before publishing results.

No public confirmation of this workflow was found.

### Architecture Summary

Public Data Sources
        |
Document Ingestion
        |
AI Event Extraction
        |
Entity Resolution
        |
Financial Calculation
        |
Evidence Verification
        |
Profile Storage and Indexing
        |
RM Dashboard

Human review may intervene when evidence
or identity conflicts cannot be resolved.

### Implementation Principle

Use AI for language understanding and extraction.
Use deterministic code for arithmetic, validation,
deduplication rules and structured processing.

This architecture is a hypothesis, not a verified
description of Affluense's proprietary system.

## 7. Engineering Challenges

## 8. Business Model

## 9. References
