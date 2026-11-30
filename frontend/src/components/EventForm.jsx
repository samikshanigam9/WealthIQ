import { useState } from "react";
import { ArrowRight, LoaderCircle, Search } from "lucide-react";

const initialForm = {
  company_name: "",
  event_name: "",
  event_type: "ipo",
  event_date: "",
  source_url: "",
  description: "",
};

export default function EventForm({ onSubmit, loading }) {
  const [form, setForm] = useState(initialForm);

  function update(event) {
    setForm((previous) => ({
      ...previous,
      [event.target.name]: event.target.value,
    }));
  }

  async function handleSubmit(event) {
    event.preventDefault();

    const payload = {
      ...form,
      company_name: form.company_name.trim(),
      event_name: form.event_name.trim(),
      event_date: form.event_date || null,
      source_url: form.source_url || null,
      description: form.description || null,
    };

    const success = await onSubmit(payload);

    if (success) {
      setForm(initialForm);
    }
  }

  return (
    <section className="panel">
      <div className="panel-heading">
        <div className="section-icon">
          <Search size={21} />
        </div>
        <div>
          <h2>Discover a financial event</h2>
          <p>Begin an evidence-backed transaction investigation.</p>
        </div>
      </div>

      <form onSubmit={handleSubmit}>
        <div className="form-grid">
          <label>
            Company name *
            <input
              name="company_name"
              placeholder="Enter company name"
              value={form.company_name}
              onChange={update}
              minLength={2}
              maxLength={255}
              required
            />
          </label>

          <label>
            Event type *
            <select
              name="event_type"
              value={form.event_type}
              onChange={update}
            >
              <option value="ipo">Initial Public Offering</option>
              <option value="acquisition">Acquisition</option>
              <option value="buyback">Share Buyback</option>
              <option value="secondary_sale">Secondary Sale</option>
              <option value="other">Other Financial Event</option>
            </select>
          </label>

          <label>
            Event name *
            <input
              name="event_name"
              placeholder="Enter financial event"
              value={form.event_name}
              onChange={update}
              minLength={2}
              maxLength={255}
              required
            />
          </label>

          <label>
            Event date
            <input
              type="date"
              name="event_date"
              value={form.event_date}
              onChange={update}
            />
          </label>

          <label className="full-width">
            Official source URL (optional)
            <input
              type="url"
              name="source_url"
              placeholder="https://..."
              value={form.source_url}
              onChange={update}
            />
          </label>

          <label className="full-width">
            Additional context
            <textarea
              name="description"
              placeholder="Describe the transaction or relevant public disclosure..."
              value={form.description}
              onChange={update}
              rows={3}
            />
          </label>
        </div>

        <button className="primary-button" disabled={loading}>
          {loading ? (
            <LoaderCircle size={17} className="spin" />
          ) : (
            <ArrowRight size={17} />
          )}
          {loading ? "Creating event..." : "Create research event"}
        </button>
      </form>
    </section>
  );
}
