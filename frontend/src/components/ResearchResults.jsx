import {
  ShieldAlert,
  FileText,
  ExternalLink,
} from "lucide-react";

function SafeSourceLink({ url }) {
  if (!url) return null;

  try {
    const parsed = new URL(url);

    if (!["http:", "https:"].includes(parsed.protocol)) {
      return null;
    }

    return (
      <a
        href={parsed.href}
        target="_blank"
        rel="noopener noreferrer"
        className="source-link"
      >
        <ExternalLink size={13} />
        Open source
      </a>
    );
  } catch {
    return null;
  }
}

export default function ResearchResults({ results }) {
  const records = Array.isArray(results?.ranked_records)
    ? results.ranked_records
    : [];

  return (
    <section className="panel">
      <div className="section-header">
        <div>
          <h2>Evidence-backed research</h2>
          <p>Documentary findings ordered by research quality.</p>
        </div>
        <span className="badge">
          {records.length} records
        </span>
      </div>

      {records.length === 0 ? (
        <div className="empty-state">
          <FileText size={34} />
          <h3>No research results yet</h3>
          <p>Results will appear after the research engine executes.</p>
        </div>
      ) : (
        records.map((item, index) => {
          const record = item.record || {};
          const calculation = item.calculation || {};
          const verification = item.verification || {};
          const brief = item.rm_brief || {};

          return (
            <article
              className="research-card"
              key={item.record_index ?? index}
            >
              <div className="section-header">
                <div>
                  <span className="eyebrow">
                    RESEARCH RECORD {item.rank}
                  </span>
                  <h2>
                    {record.full_name || "Unverified participant"}
                  </h2>
                  <p>
                    {record.company_name || "Company unconfirmed"}
                    {" · "}
                    {record.role || "Role unconfirmed"}
                  </p>
                </div>
                <span className="badge warning">
                  <ShieldAlert size={13} />
                  Review required
                </span>
              </div>

              <div className="result-metrics">
                <div>
                  <small>Candidate gross consideration</small>
                  <strong>
                    {calculation.amount_display || "Unknown"}
                  </strong>
                </div>
                <div>
                  <small>Research quality score</small>
                  <strong>{item.research_score ?? "—"}</strong>
                </div>
                <div>
                  <small>Liquidity status</small>
                  <strong>
                    {item.liquidity?.liquidity_status || "Unknown"}
                  </strong>
                </div>
              </div>

              <div className="brief-box">
                <h3>Relationship Manager brief</h3>
                <p>{brief.summary || "No brief available."}</p>
              </div>

              <p className="calculation-note">
                {calculation.calculation_details ||
                  "Calculation details unavailable"}
              </p>

              <details>
                <summary>Evidence and source references</summary>

                {(Array.isArray(verification.evidence) ? verification.evidence : []).map(
                  (evidence, evidenceIndex) => (
                    <div
                      className="evidence-item"
                      key={evidenceIndex}
                    >
                      <strong>{evidence.field}</strong>
                      <p>{evidence.supporting_text}</p>
                      <small>
                        {evidence.page_number
                          ? `PDF page ${evidence.page_number}`
                          : "Document text"}
                      </small>
                      <p>
                        {evidence.quote_verified
                          ? "Quotation matched"
                          : "Quotation not verified"}
                      </p>
                      <SafeSourceLink url={evidence.source_url} />
                    </div>
                  )
                )}
              </details>

              {item.has_conflict && (
                <div className="warning-box">
                  Conflicting disclosures require investigation.
                </div>
              )}
            </article>
          );
        })
      )}
    </section>
  );
}
