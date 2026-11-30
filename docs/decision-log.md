# WealthIQ — Engineering Decision Log

**Author:** Samiksha Nigam  
**Assignment:** Klypup FDE Intern  
**Started:** 26 November 2026  
**Last Updated:** 28 November 2026

---

## Purpose

This log records engineering decisions, alternatives,
trade-offs and conditions under which decisions
should be reconsidered.

Decisions are recorded during development rather
than reconstructed after completion.

---

## D01 — Product Scope

**Date:** 26 November 2026  
**Status:** Accepted

### Decision

Should WealthIQ reproduce the entire Affluense
platform or focus on a financial-event engine?

### Options Considered

1. Complete Affluense product clone.
2. Focused financial-event intelligence system.

### Chosen Approach

Focused financial-event intelligence system.

### Reason

The assignment prioritises accurate, evidence-backed
financial event processing.

A complete clone would introduce unnecessary
complexity and reduce development time available
for verification and testing.

### What Would Make Me Change It

A validated client requirement for additional
features that cannot be satisfied by the existing
financial-event workflow.

---

## D02 — Financial Calculations

**Date:** 26 November 2026  
**Status:** Proposed

### Decision

Should financial amounts be calculated by an LLM
or deterministic Python code?

### Options Considered

1. LLM-generated financial calculations.
2. Deterministic calculation functions.
3. Hybrid extraction and calculation.

### Chosen Approach

LLM-based extraction followed by deterministic
Python calculations.

### Reason

LLMs can interpret unstructured financial
documents but may produce incorrect arithmetic
or unsupported figures.

Deterministic calculations are reproducible,
auditable and easier to test.

### What Would Make Me Change It

More complex financial instruments may require
specialised calculation functions, but numerical
results should remain deterministic.

---

## D03 — Entity Resolution Strategy

**Date:** 26 November 2026  
**Status:** Proposed

### Decision

How should the system match individuals across
different financial documents?

### Options Considered

1. Exact name matching.
2. Fuzzy name matching alone.
3. Contextual matching with uncertainty handling.

### Chosen Approach

Contextual matching with conservative merge rules.

### Reason

Exact matching misses spelling variations.
Fuzzy matching alone risks merging unrelated
individuals.

Company, role and transaction context provide
additional evidence for identity resolution.

### What Would Make Me Change It

Testing may reveal that additional verified
identifiers or stronger matching techniques
are required.

---

## D04 — Deployment and Database Architecture

**Date:** 26 November 2026  
**Status:** Accepted

### Decision

Should WealthIQ remain locally hosted or be
deployed as a cloud-based application with
persistent database integration?

### Options Considered

1. Local application with local storage.
2. Cloud deployment with temporary processing.
3. Cloud deployment with persistent database.

### Stakeholder Clarification

Siddhant Jaiswal confirmed via LinkedIn on
26 November 2026 at 8:12 PM that the application
should be deployed and connected to a database.

He clarified that the local-only data handling
requirement in the assignment needs updating.

He also emphasised building a thorough solution
from both the technical workflow and relationship
manager use-case perspectives.

### Chosen Approach

Cloud-deployed application with persistent
database integration.

### Reason

Direct stakeholder clarification resolves the
conflicting local-only storage and deployment
requirements.

Persistent storage also supports research history,
caching, repeat-run analysis and improved RM
workflows.

### Additional Considerations

- Public and permitted data only.
- No personal contact information.
- Secure API key management.
- Controlled database access.
- Data retention and deletion controls.

### What Would Make Me Change It

New security requirements, infrastructure
constraints or client-specific deployment
restrictions.

---

## D05 — Database Technology Selection

**Date:** 28 November 2026  
**Status:** Accepted

### Decision

Which relational database should WealthIQ use?

### Options Considered

1. SQLite.
2. PostgreSQL.
3. MySQL.

### Chosen Approach

MySQL with SQLAlchemy and PyMySQL.

### Reason

MySQL supports the relational storage,
transaction records, evidence references,
research history and caching required
by WealthIQ.

Existing familiarity with MySQL reduces
development complexity and debugging time.

SQLAlchemy provides an ORM abstraction that
reduces direct dependency on database-specific
implementation details.

### Validation

Successfully established Python-to-MySQL
connectivity using SQLAlchemy and PyMySQL.

Verified the active database using:

    SELECT DATABASE();

Terminal output:

    Connected: wealthiq

### What Would Make Me Change It

Deployment limitations, scalability requirements
or specialised database capabilities.

---

## Decision Summary

| ID | Decision | Status |
|----|----------|--------|
| D01 | Focused product scope | Accepted |
| D02 | Deterministic financial calculations | Proposed |
| D03 | Contextual entity resolution | Proposed |
| D04 | Cloud deployment with database | Accepted |
| D05 | MySQL database selection | Accepted |
| D07 | Custom bounded agent orchestration | Proposed |
| D08 | Decimal calculations and liquidity classification | Proposed |
| D09 | Conservative identity and evidence verification | Proposed |
| D10 | Research prioritization and RM briefs | Proposed |
| D11 | Cost accounting and persistent caching | Proposed |

Additional decisions will be recorded during
implementation and testing.
---

## D06 — Research Source Prioritization

**Date:** 29 November 2026
**Status:** Proposed — implementation pending validation

### Decision

Should the research engine treat all discovered
sources equally or prioritize authoritative sources?

### Options Considered

1. Treat every search result equally.
2. Rank sources using search relevance alone.
3. Prioritize regulatory filings and official disclosures.

### Chosen Approach

Authority-based source prioritization followed
by evidence verification.

### Reason

Search relevance does not guarantee financial
accuracy. Official filings and disclosures provide
a stronger starting point for financial claims.

### Trade-offs

Restricted source access may reduce coverage.
Some official documents may be inaccessible,
incomplete or difficult to parse.

### What Would Make Me Change It

Evidence that the prioritization strategy
systematically excludes relevant, reliable
financial disclosures.



---

## D07 — Agent Orchestration Strategy

**Date:** 29 November 2026
**Status:** Proposed — implementation under validation

### Decision

Should WealthIQ use autonomous agents,
framework-managed agents or custom orchestration?

### Options Considered

1. Fully autonomous agent execution.
2. Framework-based orchestration.
3. Custom bounded Python orchestration.

### Chosen Approach

Custom Python orchestration with specialized
research, extraction and follow-up components.

### Reason

Explicit execution stages improve observability,
debugging, evidence traceability and resource control.

LLMs handle document interpretation while
deterministic code handles workflow execution
and validation.

### Trade-offs

More orchestration logic requires manual
implementation and testing.

### What Would Make Me Change It

Requirements for distributed execution,
complex branching or advanced recovery mechanisms.


---

## D08 — Financial Precision and Liquidity Classification

**Date:** 29 November 2026
**Status:** Proposed — implementation under validation

### Decision

How should WealthIQ calculate monetary proceeds
and distinguish transaction value from realized cash?

### Options Considered

1. LLM-generated financial amounts.
2. Floating-point arithmetic.
3. Decimal-based deterministic calculations.

### Chosen Approach

Deterministic Decimal arithmetic using documented
transaction inputs, explicit currency validation
and conservative liquidity classification.

### Reason

Financial calculations must be reproducible
and auditable.

Transaction consideration, shareholding value
and realized cash are different concepts.

### Trade-offs

Strict evidence requirements may produce more
unknown results when disclosures are incomplete.

### What Would Make Me Change It

Support for additional financial instruments,
verified currency conversion or more complex
transaction structures.


---

## D09 — Conservative Identity and Evidence Verification

**Date:** 29 November 2026
**Status:** Proposed — implementation under validation

### Decision

Should WealthIQ automatically merge similar identities
and accept claims based on extracted quotations?

### Options Considered

1. Automatic name-based matching.
2. LLM-only identity and evidence verification.
3. Contextual matching with explicit uncertainty.

### Chosen Approach

Contextual identity matching, field-level quotation
checks, conflict detection and manual review.

### Reason

Incorrect identity attribution can associate
financial transactions with the wrong individual.

Quotation matching alone cannot establish
semantic correctness or confirmed payment.

### Trade-offs

Conservative verification increases manual
review requirements and may reduce coverage.

### What Would Make Me Change It

Reliable entity identifiers, independently validated
matching performance and stronger evidence
verification mechanisms.


---

## D10 — Research Prioritization and RM Briefs

**Date:** 29 November 2026
**Status:** Proposed — implementation under validation

### Decision

How should WealthIQ prioritize research records
and generate Relationship Manager summaries?

### Options Considered

1. Rank records using estimated monetary amounts.
2. Use LLM-generated rankings and unrestricted summaries.
3. Use deterministic evidence-quality ranking
   and controlled summary templates.

### Chosen Approach

Deterministic research prioritization based on
evidence completeness, contextual information,
transaction availability and unresolved conflicts.

Generate RM briefs using controlled templates.

### Reason

Unverified financial amounts should not be treated
as confirmed facts.

Controlled summaries improve consistency,
traceability and transparency while reducing
additional LLM expenditure.

### Trade-offs

Template-generated summaries may be less natural
and require additional customization.

### What Would Make Me Change It

Validated evidence-quality metrics, approved
client requirements and demonstrated improvements
from grounded language-model summaries.


---

## D11 — Cost Accounting and Persistent Caching

**Date:** 29 November 2026
**Status:** Proposed — implementation under validation

### Decision

How should WealthIQ control repeated research
costs and track external API expenditure?

### Options Considered

1. Repeat all research operations on every request.
2. Maintain temporary in-memory caching.
3. Persistent versioned caching and explicit cost accounting.

### Chosen Approach

MySQL-backed caching with expiration timestamps,
versioned cache keys, usage-based cost calculation
and pre-operation budget reservations.

### Reason

Repeated processing of unchanged financial
documents wastes time and API credits.

Persistent cost records improve reproducibility,
auditability and operational transparency.

### Trade-offs

Cached financial information can become outdated.
Budget reservations depend on accurate pricing
and conservative operation estimates.

### What Would Make Me Change It

Higher concurrency requirements, distributed
processing or more demanding cache invalidation
and cost-accounting requirements.
