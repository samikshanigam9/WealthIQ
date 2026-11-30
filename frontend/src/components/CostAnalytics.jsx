import { Download, Wallet } from "lucide-react";
import { api } from "../services/api";

export default function CostAnalytics({ cost, runId }) {
  const amount =
    cost?.logged_cost_usd == null
      ? null
      : Number(cost.logged_cost_usd);

  const validAmount = amount !== null && Number.isFinite(amount);

  const budgetUsed = validAmount
    ? Math.min((amount / 2) * 100, 100)
    : 0;

  return (
    <section className="panel">
      <div className="section-header">
        <div>
          <h2>Cost analytics</h2>
          <p>Measured expenditure and token consumption.</p>
        </div>
        {runId && (
          <button
            className="secondary-button"
            onClick={async () => {
              try {
                const token = sessionStorage.getItem(
                  "wealthiq_access_token"
                );

                const response = await fetch(
                  api.costCsvUrl(runId),
                  {
                    headers: token
                      ? { Authorization: `Bearer ${token}` }
                      : {},
                  }
                );

                if (!response.ok) {
                  throw new Error("CSV export failed.");
                }

                const blob = await response.blob();
                const url = URL.createObjectURL(blob);
                const link = document.createElement("a");

                link.href = url;
                link.download = `wealthiq-run-${runId}-cost.csv`;
                link.click();

                URL.revokeObjectURL(url);
              } catch (error) {
                alert(error.message);
              }
            }}
          >
            <Download size={16} />
            Export CSV
          </button>
        )}
      </div>

      {!cost ? (
        <div className="empty-state">
          <Wallet size={32} />
          <h3>No cost report available</h3>
          <p>Select a research run to view logged costs.</p>
        </div>
      ) : (
        <>
          <div className="result-metrics">
            <div>
              <small>Logged API cost</small>
              <strong>
                {validAmount ? `$${amount.toFixed(6)}` : "Unknown"}
              </strong>
            </div>
            <div>
              <small>Input tokens</small>
              <strong>
                {cost.total_input_tokens ?? "Unknown"}
              </strong>
            </div>
            <div>
              <small>Output tokens</small>
              <strong>
                {cost.total_output_tokens ?? "Unknown"}
              </strong>
            </div>
          </div>

          <div className="budget-section">
            <div className="section-header">
              <span>Event spending target</span>
              <strong>$2.00</strong>
            </div>
            <div className="progress-track">
              <div
                className="progress-fill"
                style={{ width: `${budgetUsed}%` }}
              />
            </div>
            <small>
              {validAmount
                ? `${(amount / 2 * 100).toFixed(2)}% of target`
                : "Actual expenditure not established"}
            </small>
          </div>

          <div className="result-metrics">
            <div>
              <small>Runtime</small>
              <strong>
                {cost.runtime_seconds == null
                  ? "—"
                  : `${cost.runtime_seconds}s`}
              </strong>
            </div>
            <div>
              <small>Cache hit</small>
              <strong>{cost.cache_hit ? "Yes" : "No"}</strong>
            </div>
            <div>
              <small>Logged operations</small>
              <strong>{cost.operation_count ?? "—"}</strong>
            </div>
          </div>

          <p className="calculation-note">
            Cost scope: {cost.cost_scope || "Logged operations only"}.
          </p>
        </>
      )}
    </section>
  );
}
