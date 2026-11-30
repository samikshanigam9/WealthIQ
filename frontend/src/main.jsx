
// Remove referral tracking parameters.
const cleanUrl = new URL(window.location.href);

for (const key of [...cleanUrl.searchParams.keys()]) {
    if (key.toLowerCase().startsWith("utm_")) {
        cleanUrl.searchParams.delete(key);
    }
}

window.history.replaceState(
    window.history.state,
    "",
    cleanUrl.pathname + cleanUrl.search + cleanUrl.hash
);

import React from "react";
import ReactDOM from "react-dom/client";

import App from "./App.jsx";
import AccessGate from "./components/AccessGate.jsx";
import "./index.css";

ReactDOM.createRoot(
  document.getElementById("root")
).render(
  <React.StrictMode>
    <AccessGate>
      <App />
    </AccessGate>
  </React.StrictMode>
);
