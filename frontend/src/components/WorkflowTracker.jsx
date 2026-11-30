import { Circle, CheckCircle2, LoaderCircle } from "lucide-react";

const stages = [
  ["event_intake", "Event intake"],
  ["source_discovery", "Source discovery"],
  ["data_extraction", "Financial extraction"],
  ["follow_up", "Follow-up investigation"],
  ["financial_calculation", "Financial calculation"],
  ["verification", "Evidence verification"],
  ["ranking", "Research prioritization"],
];

export default function WorkflowTracker({ run }) {
  const activeIndex = stages.findIndex(
    ([id]) => id === run?.current_stage
  );

  const awaitingReview =
    run?.current_stage === "awaiting_manual_review";

  return (
    <section className="panel">
      <div className="section-header">
        <div>
          <h2>Research workflow</h2>
          <p>Execution status of the selected run.</p>
        </div>
        <span className="badge">
          {run?.status || "Not started"}
        </span>
      </div>

      <div className="workflow-list">
        {stages.map(([id, label], index) => {
          const complete =
            awaitingReview ||
            run?.status === "completed" ||
            (activeIndex > index);

          const active =
            activeIndex === index &&
            run?.status === "running";

          return (
            <div className="workflow-step" key={id}>
              {complete ? (
                <CheckCircle2 size={19} className="green" />
              ) : active ? (
                <LoaderCircle size={19} className="spin green" />
              ) : (
                <Circle size={19} className="muted-icon" />
              )}
              <span>{label}</span>
              <small>
                {complete
                  ? "Processed"
                  : active
                  ? "Running"
                  : "Pending"}
              </small>
            </div>
          );
        })}
      </div>

      {run?.error_message && (
        <div className="warning-box">{run.error_message}</div>
      )}
    </section>
  );
}
