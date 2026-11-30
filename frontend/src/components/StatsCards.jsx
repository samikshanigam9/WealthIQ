import {
  Landmark,
  Activity,
  Wallet,
  FileCheck2,
} from "lucide-react";

export default function StatsCards({ events, runs, results }) {
  const cards = [
    {
      label: "Financial events",
      value: events.length,
      detail: "Loaded event records",
      Icon: Landmark,
    },
    {
      label: "Research runs",
      value: runs.length,
      detail: "Selected event",
      Icon: Activity,
    },
    {
      label: "Research records",
      value: results?.total_records ?? "—",
      detail: "Selected research run",
      Icon: FileCheck2,
    },
    {
      label: "Event budget",
      value: "$2.00",
      detail: "Target spending limit",
      Icon: Wallet,
    },
  ];

  return (
    <div className="stats-grid">
      {cards.map(({ label, value, detail, Icon }) => (
        <div className="stat-card" key={label}>
          <div className="stat-top">
            <span>{label}</span>
            <Icon size={19} />
          </div>
          <strong>{value}</strong>
          <small>{detail}</small>
        </div>
      ))}
    </div>
  );
}
