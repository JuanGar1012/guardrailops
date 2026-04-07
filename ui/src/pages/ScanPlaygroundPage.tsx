import { FormEvent, useState } from "react";

import { FindingList } from "../components/FindingList";
import { PageHeader } from "../components/PageHeader";
import { Panel } from "../components/Panel";
import { StatusPill } from "../components/StatusPill";
import { executeScan } from "../lib/api";
import type { ScanResponse } from "../types/api";

const initialForm = {
  prompt: "",
  context: "",
  output: "",
  structured_response: "",
  required_keys: "decision,reason",
};

export function ScanPlaygroundPage() {
  const [form, setForm] = useState(initialForm);
  const [result, setResult] = useState<ScanResponse | null>(null);
  const [loading, setLoading] = useState(false);

  async function onSubmit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    setLoading(true);
    try {
      const payload = {
        prompt: form.prompt,
        context: form.context || undefined,
        output: form.output || undefined,
        structured_response: form.structured_response || undefined,
        expected_schema: form.structured_response
          ? {
              required_keys: form.required_keys
                .split(",")
                .map((key) => key.trim())
                .filter(Boolean),
              strict_json: true,
            }
          : undefined,
      };
      setResult(await executeScan(payload));
    } finally {
      setLoading(false);
    }
  }

  return (
    <div className="space-y-6">
      <PageHeader
        eyebrow="Interactive Validation"
        title="Scan Playground"
        description="Submit prompts, retrieved context, model output, and structured payloads into the local rule engine to evaluate policy risk and output reliability."
      />

      <div className="grid gap-6 xl:grid-cols-[0.95fr_1.05fr]">
        <Panel title="Run a Guardrail Scan" eyebrow="Input Harness">
          <form className="space-y-4" onSubmit={onSubmit}>
            {[
              { key: "prompt", label: "Prompt", required: true, rows: 5 },
              { key: "context", label: "Context", required: false, rows: 5 },
              { key: "output", label: "Model Output", required: false, rows: 6 },
              { key: "structured_response", label: "Structured Response JSON", required: false, rows: 6 },
            ].map((field) => (
              <label key={field.key} className="block">
                <span className="mb-2 block text-sm text-mist/70">{field.label}</span>
                <textarea
                  required={field.required}
                  rows={field.rows}
                  value={form[field.key as keyof typeof form]}
                  onChange={(event) => setForm((current) => ({ ...current, [field.key]: event.target.value }))}
                  className="w-full rounded-2xl border border-white/10 bg-black/20 px-4 py-3 text-sm text-white outline-none transition focus:border-signal/50"
                />
              </label>
            ))}
            <label className="block">
              <span className="mb-2 block text-sm text-mist/70">Expected Schema Keys</span>
              <input
                value={form.required_keys}
                onChange={(event) => setForm((current) => ({ ...current, required_keys: event.target.value }))}
                className="w-full rounded-2xl border border-white/10 bg-black/20 px-4 py-3 text-sm text-white outline-none transition focus:border-signal/50"
                placeholder="decision,reason"
              />
            </label>
            <button
              type="submit"
              disabled={loading}
              className="rounded-2xl bg-signal px-5 py-3 font-medium text-ink transition hover:brightness-110 disabled:cursor-not-allowed disabled:opacity-70"
            >
              {loading ? "Running scan..." : "Run scan"}
            </button>
          </form>
        </Panel>

        <Panel
          title="Latest Result"
          eyebrow="Assessment"
          action={result ? <StatusPill value={result.summary.status} /> : undefined}
        >
          {result ? (
            <div className="space-y-6">
              <div className="grid gap-4 md:grid-cols-3">
                <div className="rounded-2xl bg-black/20 p-4">
                  <p className="text-sm text-mist/60">Score</p>
                  <p className="mt-2 font-heading text-4xl text-white">{result.summary.score}</p>
                </div>
                <div className="rounded-2xl bg-black/20 p-4">
                  <p className="text-sm text-mist/60">Failed Checks</p>
                  <p className="mt-2 font-heading text-4xl text-white">{result.summary.failed_checks}</p>
                </div>
                <div className="rounded-2xl bg-black/20 p-4">
                  <p className="text-sm text-mist/60">Triggered Rules</p>
                  <p className="mt-2 font-heading text-2xl text-white">{result.triggered_rules.length}</p>
                </div>
              </div>
              <div className="rounded-3xl border border-white/10 bg-black/20 p-5">
                <p className="font-mono text-xs uppercase tracking-[0.2em] text-mist/55">Run Summary</p>
                <p className="mt-3 text-sm leading-6 text-mist/80">{result.summary.narrative}</p>
              </div>
              <FindingList findings={result.findings} />
            </div>
          ) : (
            <p className="text-sm leading-6 text-mist/65">
              Run a scan to inspect flagged rules, severity, evidence, and remediation guidance.
            </p>
          )}
        </Panel>
      </div>
    </div>
  );
}

