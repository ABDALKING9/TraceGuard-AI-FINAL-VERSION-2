import type { MetaResponse } from "../api/types";
import { PanelHeading } from "../components/ui";

export function Methodology({ meta }: { meta: MetaResponse | null }) {
  const thresholds = meta?.risk_thresholds ?? {};
  return (
    <>
      <div className="page-heading">
        <div>
          <h1>Methodology & Limitations</h1>
          <p>How TraceGuard analyses content and what its results mean.</p>
        </div>
      </div>

      <div className="notice">
        <div>
          <strong>Core principle</strong>
          <p>
            TraceGuard AI is an offline academic prototype that analyses synthetic social-media content using rule-based detection and machine learning. Its results help analysts prioritize records for human review. A risk score or model prediction is not proof of criminal activity.
          </p>
        </div>
      </div>

      <div className="method-grid">
        <section className="panel">
          <PanelHeading title="Rule-based analysis" subtitle="Deterministic scoring" />
          <p className="body-copy">
            Normalizes message text, detects predefined suspicious phrases and patterns, considers benign contextual language, and generates a risk score from 0–100.
          </p>
          <ul>
            <li>Low: 0–{Math.max(0, (thresholds.Low ?? 25) - 1)}</li>
            <li>Moderate: {thresholds.Low ?? 25}–{Math.max(0, (thresholds.Moderate ?? 50) - 1)}</li>
            <li>Elevated: {thresholds.Moderate ?? 50}–{Math.max(0, (thresholds.Elevated ?? 75) - 1)}</li>
            <li>High: {thresholds.Elevated ?? 75}–100</li>
          </ul>
        </section>

        <section className="panel">
          <PanelHeading title="Machine learning analysis" subtitle="TF-IDF + LogisticRegression" />
          <p className="body-copy">
            TraceGuard uses TF-IDF and LogisticRegression to classify text using a synthetic labelled dataset. Its output supports review prioritization and is not a calibrated probability of wrongdoing.
          </p>
          <ul>
            <li>Model: TF-IDF + LogisticRegression</li>
            <li>Dataset: 192 labelled synthetic examples</li>
            <li>Execution: Local/offline</li>
            <li>Limitation: Performance on synthetic data does not establish real-world accuracy</li>
          </ul>
        </section>

        <section className="panel">
          <PanelHeading title="Limitations" subtitle="What this prototype cannot do" />
          <ul>
            <li>All demonstration records are synthetic.</li>
            <li>No live Telegram, WhatsApp or Instagram data is collected.</li>
            <li>Rule-based and ML results can produce errors.</li>
            <li>Relationships are predefined demonstration data, not automatically discovered coordination.</li>
            <li>Human review is required before taking action.</li>
          </ul>
        </section>

        <section className="panel">
          <PanelHeading title="Data provenance" subtitle="Local SQLite database" />
          <p className="body-copy muted">
            {meta?.synthetic_data_notice ??
              "Every account, content record, case and relationship in this instance is synthetic and offline."}
          </p>
          <ul>
            <li>Accounts, messages and posts are generated from a deterministic template corpus.</li>
            <li>Cases, notes and relationships are seeded fixtures with explicit evidence text.</li>
            <li>ML model and metrics are persisted as local files (no network).</li>
            <li>No network request leaves the machine; the backend runs on 127.0.0.1 only.</li>
          </ul>
        </section>
      </div>
    </>
  );
}