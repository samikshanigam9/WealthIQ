import { FolderOpen, ArrowUpRight } from "lucide-react";

export default function EventHistory({
  events,
  selectedId,
  onSelect,
}) {
  return (
    <section className="panel">
      <div className="section-header">
        <div>
          <h2>Financial event history</h2>
          <p>Browse previously registered financial events.</p>
        </div>
        <span className="badge">{events.length} loaded</span>
      </div>

      {events.length === 0 ? (
        <div className="empty-state">
          <FolderOpen size={30} />
          <h3>No financial events</h3>
          <p>Create an event to begin research.</p>
        </div>
      ) : (
        <div className="table-wrapper">
          <table>
            <thead>
              <tr>
                <th>Company / Event</th>
                <th>Type</th>
                <th>Date</th>
                <th>Status</th>
                <th>Open</th>
              </tr>
            </thead>
            <tbody>
              {(Array.isArray(events) ? events : []).map((event) => (
                <tr
                  key={event.id}
                  className={selectedId === event.id ? "selected-row" : ""}
                >
                  <td>
                    <strong>{event.company_name}</strong>
                    <small>{event.event_name}</small>
                  </td>
                  <td>{event.event_type}</td>
                  <td>{event.event_date || "—"}</td>
                  <td>
                    <span className="badge">
                      {event.status || "unknown"}
                    </span>
                  </td>
                  <td>
                    <button
                      className="icon-button"
                      aria-label={`Open ${event.event_name}`}
                      onClick={() => onSelect(event)}
                    >
                      <ArrowUpRight size={18} />
                    </button>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </section>
  );
}
