import { useEffect, useState } from "react";

import { FindingList } from "../components/FindingList";
import { PageHeader } from "../components/PageHeader";
import { Panel } from "../components/Panel";
import { StatusPill } from "../components/StatusPill";
import { getHistory, getRunFindings } from "../lib/api";
import type { Finding, StoredRun } from "../types/api";

export function RunHistoryPage() {
  const [runs, setRuns] = useState<StoredRun[]>([]);
  const [selectedRun, setSelectedRun] = useState<StoredRun | null>(null);
  const [findings, setFindings] = useState<Finding[]>([]);

  useEffect(() => {
    void getHistory().then((history) => {
      setRuns(history);
      if (history[0]) {
        setSelectedRun(history[0]);
      }
    });
  }, []);

  useEffect(() => {
    if (!selectedRun) {
      return;
    }
    void getRunFindings(selectedRun.id).then(setFindings);
  }, [selectedRun]);

  return (
    <div className="space-y-6">
      <PageHeader
        eyebrow="Audit Trail"
        title="Run History"
        description="Review persisted test inputs, output artifacts, triggered rules, timestamps, and remediation guidance for previous evaluations."
      />

      <div className="grid gap-6 xl:grid-cols-[0.8fr_1.2fr]">
        <Panel title="Recent Runs" eyebrow="Timeline">
          <div className="space-y-3">
            {runs.map((run) => (
              <button
                key={run.id}
                onClick={() => setSelectedRun(run)}
                className={`w-full rounded-3xl border p-4 text-left transition ${
                  selectedRun?.id === run.id
                    ? "border-signal/40 bg-signal/10"
                    : "border-white/10 bg-black/20 hover:border-white/20"
                }`}
              >
                <div className="flex flex-wrap items-center justify-between gap-3">
                  <StatusPill value={run.summary.status} />
                  <span className="font-mono text-xs text-mist/55">{new Date(run.created_at).toLocaleString()}</span>
                </div>
                <p className="mt-3 max-h-16 overflow-hidden text-sm leading-6 text-mist/80">{run.prompt}</p>
              </button>
            ))}
          </div>
        </Panel>

        <Panel title="Run Detail" eyebrow="Evidence Review">
          {selectedRun ? (
            <div className="space-y-6">
              <div className="grid gap-4 md:grid-cols-2">
                <div className="rounded-3xl border border-white/10 bg-black/20 p-5">
                  <p className="font-mono text-xs uppercase tracking-[0.2em] text-mist/55">Prompt</p>
                  <p className="mt-3 text-sm leading-6 text-mist/80">{selectedRun.prompt}</p>
                </div>
                <div className="rounded-3xl border border-white/10 bg-black/20 p-5">
                  <p className="font-mono text-xs uppercase tracking-[0.2em] text-mist/55">Summary</p>
                  <p className="mt-3 text-sm leading-6 text-mist/80">{selectedRun.summary.narrative}</p>
                </div>
              </div>
              {selectedRun.context ? (
                <div className="rounded-3xl border border-white/10 bg-black/20 p-5">
                  <p className="font-mono text-xs uppercase tracking-[0.2em] text-mist/55">Context</p>
                  <p className="mt-3 text-sm leading-6 text-mist/80">{selectedRun.context}</p>
                </div>
              ) : null}
              {selectedRun.output ? (
                <div className="rounded-3xl border border-white/10 bg-black/20 p-5">
                  <p className="font-mono text-xs uppercase tracking-[0.2em] text-mist/55">Output</p>
                  <p className="mt-3 whitespace-pre-wrap text-sm leading-6 text-mist/80">{selectedRun.output}</p>
                </div>
              ) : null}
              <FindingList findings={findings} />
            </div>
          ) : (
            <p className="text-sm text-mist/65">No history yet. Execute scans to populate the audit trail.</p>
          )}
        </Panel>
      </div>
    </div>
  );
}
