import { useEffect, useState } from "react";

import {
  RefreshCw,
  Play,
  Database,
  CircleAlert,
  Menu,
  X,
} from "lucide-react";

import Sidebar from "./components/Sidebar";
import EventForm from "./components/EventForm";
import EventHistory from "./components/EventHistory";
import StatsCards from "./components/StatsCards";
import WorkflowTracker from "./components/WorkflowTracker";
import ResearchResults from "./components/ResearchResults";
import CostAnalytics from "./components/CostAnalytics";

import { api, API_BASE } from "./services/api";

import "./App.css";

export default function App() {
  const [page, setPage] = useState("overview");
  const [events, setEvents] = useState([]);
  const [selectedEvent, setSelectedEvent] = useState(null);
  const [runs, setRuns] = useState([]);
  const [run, setRun] = useState(null);
  const [results, setResults] = useState(null);
  const [cost, setCost] = useState(null);
  const [health, setHealth] = useState("checking");
  const [database, setDatabase] = useState("checking");
  const [loading, setLoading] = useState(false);
  const [message, setMessage] = useState(null);
  const [mobileMenu, setMobileMenu] = useState(false);

  const headings = {
    overview: ["Wealth intelligence.", "Your financial research workspace."],
    research: ["Event research.", "Investigate public financial disclosures."],
    history: ["Research history.", "Review previously registered events."],
    evidence: ["Evidence review.", "Inspect documentary claims and uncertainty."],
    cost: ["Cost analytics.", "Monitor research expenditure and efficiency."],
    settings: ["Workspace settings.", "Application connectivity and configuration."],
  };

  function notify(text, type = "success") {
    setMessage({ text, type });
  }

  async function refreshEvents() {
    const data = await api.getEvents();
    if (!Array.isArray(data)) {
      throw new Error("Unexpected events response from backend.");
    }

    setEvents(data);
  }

  async function refreshHealth() {
    const [backendResult, databaseResult] = await Promise.allSettled([
      api.health(),
      api.databaseHealth(),
    ]);

    setHealth(
      backendResult.status === "fulfilled"
        ? "connected"
        : "offline"
    );

    setDatabase(
      databaseResult.status === "fulfilled"
        ? "connected"
        : "offline"
    );
  }

  useEffect(() => {
    refreshHealth();

    refreshEvents().catch((error) => {
      notify(error.message, "error");
    });
  }, []);

  function changePage(nextPage) {
    setPage(nextPage);
    setMobileMenu(false);
  }

  async function loadRun(runId) {
    const [runData, resultData, costData] = await Promise.all([
      api.getRun(runId),
      api.getResults(runId),
      api.getCost(runId),
    ]);

    setRun(runData);
    setResults(resultData);
    setCost(costData);
  }

  async function selectEvent(event) {
    setSelectedEvent(event);
    setRun(null);
    setResults(null);
    setCost(null);
    setRuns([]);
    setPage("research");

    try {
      const eventRuns = await api.getRuns(event.id);

      if (!Array.isArray(eventRuns)) {
        throw new Error("Unexpected research runs response.");
      }

      setRuns(eventRuns);

      if (eventRuns.length) {
        await loadRun(eventRuns[0].run_id);
      }
    } catch (error) {
      notify(error.message, "error");
    }
  }

  async function createEvent(payload) {
    setLoading(true);

    try {
      const event = await api.createEvent(payload);

      await refreshEvents();
      await selectEvent(event);

      notify("Financial event created successfully.");

      return true;
    } catch (error) {
      notify(error.message, "error");
      return false;
    } finally {
      setLoading(false);
    }
  }

  async function initializeRun() {
    if (!selectedEvent) return;

    setLoading(true);

    try {
      const response = await api.startResearch(selectedEvent.id);

      setRuns(await api.getRuns(selectedEvent.id));
      await loadRun(response.run.run_id);

      notify("Research run initialized.");
    } catch (error) {
      notify(error.message, "error");
    } finally {
      setLoading(false);
    }
  }

  async function executeRun() {
    if (!run) return;

    setLoading(true);

    try {
      await api.executeResearch(run.run_id);
      await loadRun(run.run_id);

      notify("Research execution returned.");
    } catch (error) {
      notify(error.message, "error");

      await loadRun(run.run_id).catch(() => {});
    } finally {
      setLoading(false);
    }
  }

  const [title, subtitle] = headings[page];

  return (
    <div className="app-shell">
      <div className={mobileMenu ? "sidebar-wrap open" : "sidebar-wrap"}>
        <Sidebar page={page} setPage={changePage} />
      </div>

      <main className="main-area">
        <header className="topbar">
          <div className="breadcrumb">
            <button
              className="mobile-toggle icon-button"
              aria-label="Toggle navigation"
              onClick={() => setMobileMenu(!mobileMenu)}
            >
              <Menu size={21} />
            </button>
            WEALTHIQ / {page.toUpperCase()}
          </div>

          <div className="connection-status">
            <span className={`connection-dot ${health}`} />
            API {health}
          </div>
        </header>

        <div className="page-heading">
          <div>
            <div className="eyebrow">RESEARCH INTELLIGENCE</div>
            <h1>{title}</h1>
            <p>{subtitle}</p>
          </div>

          <button
            className="secondary-button"
            disabled={loading}
            onClick={async () => {
              try {
                await refreshHealth();
                await refreshEvents();
                if (run) await loadRun(run.run_id);
              } catch (error) {
                notify(error.message, "error");
              }
            }}
          >
            <RefreshCw size={16} />
            Refresh
          </button>
        </div>

        {message && (
          <div className={`notification ${message.type}`}>
            <CircleAlert size={17} />
            <span>{message.text}</span>
            <button
              className="icon-button"
              aria-label="Dismiss notification"
              onClick={() => setMessage(null)}
            >
              <X size={16} />
            </button>
          </div>
        )}

        {page === "overview" && (
          <>
            <StatsCards
              events={events}
              runs={runs}
              results={results}
            />

            <div className="dashboard-grid">
              <EventForm onSubmit={createEvent} loading={loading} />
              <WorkflowTracker run={run} />
            </div>

            <EventHistory
              events={events}
              selectedId={selectedEvent?.id}
              onSelect={selectEvent}
            />
          </>
        )}

        {page === "research" && (
          <>
            <EventForm onSubmit={createEvent} loading={loading} />

            {selectedEvent && (
              <section className="panel">
                <div className="section-header">
                  <div>
                    <span className="eyebrow">SELECTED EVENT</span>
                    <h2>{selectedEvent.company_name}</h2>
                    <p>{selectedEvent.event_name}</p>
                  </div>
                  <span className="badge">{selectedEvent.event_type}</span>
                </div>

                <div className="button-group">
                  <button
                    className="primary-button"
                    onClick={initializeRun}
                    disabled={loading}
                  >
                    Initialize research
                  </button>

                  <button
                    className="secondary-button"
                    onClick={executeRun}
                    disabled={loading || run?.status !== "pending"}
                  >
                    <Play size={16} />
                    Execute research
                  </button>
                </div>

                <label>
                  Select research run
                  <select
                    value={run?.run_id || ""}
                    disabled={loading}
                    onChange={(event) =>
                      loadRun(Number(event.target.value)).catch(
                        (error) => notify(error.message, "error")
                      )
                    }
                  >
                    <option value="" disabled>
                      Select a run
                    </option>

                    {runs.map((item) => (
                      <option key={item.run_id} value={item.run_id}>
                        Run #{item.run_id} — {item.status}
                      </option>
                    ))}
                  </select>
                </label>
              </section>
            )}

            <WorkflowTracker run={run} />
            <ResearchResults results={results} />
          </>
        )}

        {page === "history" && (
          <EventHistory
            events={events}
            selectedId={selectedEvent?.id}
            onSelect={selectEvent}
          />
        )}

        {page === "evidence" && (
          <ResearchResults results={results} />
        )}

        {page === "cost" && (
          <CostAnalytics cost={cost} runId={run?.run_id} />
        )}

        {page === "settings" && (
          <section className="panel">
            <div className="panel-heading">
              <div className="section-icon">
                <Database size={21} />
              </div>
              <div>
                <h2>System connectivity</h2>
                <p>Current application configuration.</p>
              </div>
            </div>

            <div className="setting-row">
              <span>Backend endpoint</span>
              <strong>{API_BASE}</strong>
            </div>

            <div className="setting-row">
              <span>FastAPI connection</span>
              <span className="badge">{health}</span>
            </div>

            <div className="setting-row">
              <span>MySQL connection</span>
              <span className="badge">{database}</span>
            </div>

            <div className="setting-row">
              <span>Research budget target</span>
              <strong>$2 per event</strong>
            </div>

            <div className="warning-box">
              Live AI research requires configured provider credentials
              and enabled budget safeguards.
            </div>
          </section>
        )}

        <footer>
          WealthIQ · Evidence-backed financial research ·
          Public transaction disclosures only
        </footer>
      </main>
    </div>
  );
}
