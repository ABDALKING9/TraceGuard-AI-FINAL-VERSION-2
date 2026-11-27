import { useState, type FormEvent } from "react";
import { LoaderCircle, ShieldCheck } from "lucide-react";

export function LoginScreen({
  onSubmit,
  demoEmail,
  demoPassword,
}: {
  onSubmit: (email: string, password: string) => Promise<void>;
  demoEmail: string;
  demoPassword: string;
  backendHint: string;
}) {
  const [email, setEmail] = useState(demoEmail);
  const [password, setPassword] = useState(demoPassword);
  const [error, setError] = useState("");
  const [busy, setBusy] = useState(false);

  async function handleSubmit(event: FormEvent) {
    event.preventDefault();
    setBusy(true);
    setError("");
    try {
      await onSubmit(email.trim(), password);
    } catch (e) {
      setError(e instanceof Error ? e.message : String(e));
    } finally {
      setBusy(false);
    }
  }

  return (
    <div className="login-screen">
      <div className="login-card">
        <div className="login-brand">
          <img src="/assets/traceguard-logo.png" alt="TraceGuard AI" style={{ height: 96, width: "auto", objectFit: "contain", display: "block", margin: "0 0 1.5rem 0" }} />
        </div>
        <h2>Sign in</h2>

        {error ? (
          <div className="alert error" role="alert" data-testid="login-error">
            <p>{error}</p>
          </div>
        ) : null}

        <form onSubmit={handleSubmit} className="login-form">
          <label className="field-label" htmlFor="login-email">
            Email
          </label>
          <input
            id="login-email"
            className="login-input"
            type="email"
            autoComplete="username"
            value={email}
            onChange={(event) => setEmail(event.target.value)}
            required
          />

          <label className="field-label" htmlFor="login-password">
            Password
          </label>
          <input
            id="login-password"
            className="login-input"
            type="password"
            autoComplete="current-password"
            value={password}
            onChange={(event) => setPassword(event.target.value)}
            required
          />

          <button className="primary-button full-button" type="submit" disabled={busy}>
            {busy ? <LoaderCircle size={16} className="spin" /> : null}
            {busy ? "Signing in..." : "Sign in"}
          </button>
        </form>
      </div>
    </div>
  );
}