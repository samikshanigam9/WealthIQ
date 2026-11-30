import { useState } from "react";
import { LockKeyhole, Layers3 } from "lucide-react";
import { API_BASE } from "../services/api";

const requiresAccess =
  import.meta.env.VITE_REQUIRE_ACCESS === "true";

export default function AccessGate({ children }) {
  const [authorized, setAuthorized] = useState(
    !requiresAccess ||
      Boolean(sessionStorage.getItem("wealthiq_access_token"))
  );

  const [password, setPassword] = useState("");
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);

  async function login(event) {
    event.preventDefault();
    setLoading(true);
    setError("");

    try {
      const response = await fetch(
        `${API_BASE}/api/v1/events?limit=1`,
        {
          headers: {
            Authorization: `Bearer ${password}`,
          },
        }
      );

      if (response.status === 401) {
        throw new Error("Invalid workspace access token.");
      }

      if (!response.ok) {
        throw new Error("Workspace service unavailable.");
      }

      sessionStorage.setItem(
        "wealthiq_access_token",
        password
      );

      setPassword("");
      setAuthorized(true);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  }

  if (authorized) {
    return (
      <>
        {requiresAccess && (
          <button
            className="workspace-logout"
            onClick={() => {
              sessionStorage.removeItem(
                "wealthiq_access_token"
              );
              setAuthorized(false);
            }}
          >
            Sign out
          </button>
        )}
        {children}
      </>
    );
  }

  return (
    <div className="access-page">
      <section className="access-card">
        <Layers3 size={32} color="#b99a62" />

        <h1>WealthIQ.</h1>
        <p>Private financial intelligence workspace</p>

        <form onSubmit={login}>
          <label>
            Workspace access token
            <input
              type="password"
              placeholder="Enter your access token"
              value={password}
              onChange={(e) => setPassword(e.target.value)}
              required
            />
          </label>

          {error && (
            <div className="warning-box">{error}</div>
          )}

          <button
            className="primary-button"
            disabled={loading}
          >
            <LockKeyhole size={16} />
            {loading ? "Verifying..." : "Access workspace"}
          </button>
        </form>

        <small>Authorized reviewers only</small>
      </section>
    </div>
  );
}
