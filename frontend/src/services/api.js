export const API_BASE =
  import.meta.env.VITE_API_BASE_URL ||
  "http://127.0.0.1:8001";

async function request(path, options = {}) {
  const response = await fetch(`${API_BASE}${path}`, {
    ...options,
    headers: {
      "Content-Type": "application/json",
      ...(sessionStorage.getItem("wealthiq_access_token")
        ? {
            Authorization: `Bearer ${sessionStorage.getItem(
              "wealthiq_access_token"
            )}`,
          }
        : {}),
      ...(options.headers || {}),
    },
  });

  const data = await response.json().catch(() => null);

  if (!response.ok) {
    const detail = data?.detail;

    throw new Error(
      typeof detail === "string"
        ? detail
        : detail
        ? JSON.stringify(detail)
        : `Request failed: ${response.status}`
    );
  }

  return data;
}

export const api = {
  health: () => request("/health"),

  databaseHealth: () => request("/health/database"),

  getEvents: () => request("/api/v1/events?limit=100"),

  createEvent: (payload) =>
    request("/api/v1/events", {
      method: "POST",
      body: JSON.stringify(payload),
    }),

  getEvent: (id) =>
    request(`/api/v1/events/${id}`),

  getSources: (id) =>
    request(`/api/v1/events/${id}/sources`),

  startResearch: (id) =>
    request(`/api/v1/research/events/${id}/start`, {
      method: "POST",
    }),

  getRuns: (id) =>
    request(`/api/v1/research/events/${id}/runs`),

  executeResearch: (id) =>
    request(`/api/v1/research/runs/${id}/execute`, {
      method: "POST",
    }),

  getRun: (id) =>
    request(`/api/v1/research/runs/${id}`),

  getResults: (id) =>
    request(`/api/v1/research/runs/${id}/results`),

  getCost: (id) =>
    request(`/api/v1/research/runs/${id}/cost`),

  costCsvUrl: (id) =>
    `${API_BASE}/api/v1/research/runs/${id}/cost/csv`,
};
