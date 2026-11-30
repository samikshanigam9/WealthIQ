# What's Broken

The prototype demonstrates live financial research,
but financial extraction remains incomplete.

In the initial Paras Healthcare IPO run, the model
extracted a monetary value of 3,000 without its
complete monetary unit. This could produce a severe
underestimate if interpreted as rupees. The system
initially withheld the amount rather than treating it
as verified proceeds.

The initial PVR INOX buyback run found preliminary
offer documents but produced no supported individual
candidate. The initial Granules India run discovered
eight URLs but could not retrieve usable documents
under the source restrictions.

Generic search queries and strict literal evidence
matching reduced coverage. We revised search queries,
included stored source URLs and improved extraction
instructions.

AI tools helped with implementation, testing and
debugging. They were less reliable when suggesting
financial interpretations, external configurations
and assumptions about document availability.

With two additional weeks, priorities would be:

1. Improve transaction-specific document retrieval.
2. Implement cross-document claim reconciliation.
3. Strengthen financial-unit and identity validation.
4. Execute bounded follow-up research.
5. Improve per-person cost attribution.
6. Add stronger access controls and evaluation tests.

The prototype requires manual review before any
financial claim or prospect recommendation is used.
