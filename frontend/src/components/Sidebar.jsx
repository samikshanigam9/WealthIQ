import {
  LayoutDashboard,
  Search,
  History,
  ShieldCheck,
  ChartNoAxesCombined,
  Settings,
  Layers3,
} from "lucide-react";

const items = [
  ["overview", "Overview", LayoutDashboard],
  ["research", "Event Research", Search],
  ["history", "Research History", History],
  ["evidence", "Evidence Review", ShieldCheck],
  ["cost", "Cost Analytics", ChartNoAxesCombined],
  ["settings", "Settings", Settings],
];

export default function Sidebar({ page, setPage }) {
  return (
    <aside className="sidebar">
      <div className="brand">
        <div className="brand-icon">
          <Layers3 size={23} />
        </div>
        <div>
          <div className="brand-name">
            Wealth<span>IQ.</span>
          </div>
          <div className="brand-subtitle">
            FINANCIAL INTELLIGENCE
          </div>
        </div>
      </div>

      <div className="nav-label">WORKSPACE</div>

      <nav>
        {items.map(([id, label, Icon]) => (
          <button
            key={id}
            className={`nav-item ${page === id ? "active" : ""}`}
            onClick={() => setPage(id)}
          >
            <Icon size={18} />
            <span>{label}</span>
          </button>
        ))}
      </nav>

      <div className="sidebar-footer">
        <div className="workspace-tag">
          <span className="status-dot" />
          Development workspace
        </div>
        <small>WealthIQ · v1.0</small>
      </div>
    </aside>
  );
}
