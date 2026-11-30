# Part A — Reverse-engineering Affluense

**Author:** Samiksha Nigam
**Assignment:** Klypup FDE Intern
**Project:** WealthIQ

## 1. Product Understanding and Probable Pipeline

Affluense is a wealth intelligence platform that
provides financial event monitoring, enriched
profiles, wealth-based filtering and relationship
mapping. [Observed: S1]

Its published materials describe the use of public
financial disclosures, exchange notices and
company announcements. [Observed: S2]

### Probable System Architecture

```mermaid
flowchart TD
    A["Public Financial Sources (Observed: S2)"]
    B["Document Ingestion (Inferred: S1, S2) - Code"]
    C["Event Extraction (Guess) - LLM + Code"]
    D["Entity Resolution (Inferred: S1, S3) - Hybrid"]
    E["Financial Calculation (Guess) - Code"]
    F["Evidence Verification (Inferred: S1, S2) - Hybrid"]
    G["Profile Indexing (Inferred: S1, S3) - Code"]
    H["RM Dashboard (Observed: S1)"]
    I["Human Review (Guess)"]

    A --> B --> C --> D --> E --> F --> G --> H
    F -->|Unresolved conflicts| I
    I --> F
```

The architecture is a reconstruction based on
public product capabilities, not a confirmed
description of Affluense's proprietary system.

LLMs are suitable for interpreting unstructured
documents and producing grounded summaries.
Deterministic code is preferable for arithmetic,
validation and structured data processing.
Human review may resolve ambiguous identities
and conflicting evidence.

## 2. Three Hardest Engineering Problems

### Entity Resolution

Different documents may refer to the same person
using initials or spelling variations. Identical
names may also represent different people.

Inferred: Consolidated profiles require identity
reconciliation [S1, S3].

Guess: Affluense may use contextual matching,
fuzzy similarity and manual review.

My approach: Match names using company, role
and transaction context. Keep uncertain
identities unresolved.

### Liquidity Attribution

Company fundraising, paper wealth and actual
personal proceeds are not equivalent.

Inferred: Different financial events require
different interpretation rules [S1, S2].

Guess: Affluense may reconcile transaction
terms with historical shareholding records.

My approach: Distinguish primary and secondary
transactions, verify transaction status, and
calculate proceeds only from sourced inputs.

### Data Freshness and Evidence Reliability

Financial announcements can be incomplete,
revised, cancelled or contradicted.

Inferred: Live monitoring and verification imply
recurring ingestion and reconciliation [S1, S2].

Guess: Incremental processing, source-priority
rules and document versioning may be used.

My approach: Preserve source URLs, publication
dates and transaction status. Flag contradictions
and suppress unsupported claims.

## 3. Business Model and Client Value

Observed: Affluense targets wealth management
professionals and provides subscription-based
access to financial intelligence [S1, S4, S5].

Inferred: Institutional buyers may include wealth
management leaders and technology teams.
Relationship managers are the operational users.

An RM reviews recent financial events, validates
the available evidence, understands the financial
context and prepares for a relevant conversation
through approved business processes.

Potential business value includes reduced manual
research and improved client acquisition.

## 4. What I Would Copy and Do Differently

I would retain event-driven discovery, structured
research and cross-source verification.

WealthIQ would prioritise:

- Explicit distinction between paper wealth
  and realised liquidity.
- Field-level evidence and source provenance.
- Reproducible financial calculations.
- Separate identity confidence indicators.
- Transparent uncertainty and limitations.

The prototype excludes personal contact
collection, comprehensive net-worth estimation
and social network mapping.

## References

[S1] Official product website:
https://www.affluense.ai/

[S2] Data sources and limitations:
https://www.affluense.ai/blog/how-affluense-ai-identifies-hni-prospects

[S3] HNI database and profile enrichment:
https://www.affluense.ai/hni-database-india

[S4] Subscription terms:
https://www.affluense.ai/terms-and-conditions

[S5] Founder interview:
https://www.hubbis.com/article/from-relationships-to-acquisition-intelligence-sumit-sahu-on-affluense-ai

### Classification Note

Observed: Publicly stated, not independently
audited.

Inferred: Reasoned from cited observations.

Guess: Plausible but unverified hypothesis.