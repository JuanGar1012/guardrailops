import { useEffect, useState } from "react";

import { PageHeader } from "../components/PageHeader";
import { Panel } from "../components/Panel";
import { StatusPill } from "../components/StatusPill";
import { executeSuite, getSuites } from "../lib/api";
import type { ScanResponse, TestSuite } from "../types/api";

export function TestSuitesPage() {
  const [suites, setSuites] = useState<TestSuite[]>([]);
  const [latestRun, setLatestRun] = useState<{
    suiteName: string;
    runs: ScanResponse[];
    passedCases: number;
    failedCases: number;
  } | null>(null);

  useEffect(() => {
    void getSuites().then(setSuites);
  }, []);

  async function runSuite(suite: TestSuite) {
    const response = await executeSuite(suite.id);
    setLatestRun({
      suiteName: response.suite_name,
      runs: response.runs,
      passedCases: response.passed_cases,
      failedCases: response.failed_cases,
    });
  }

  return (
    <div className="space-y-6">
      <PageHeader
        eyebrow="Reusable Coverage"
        title="Test Suites"
        description="Package repeatable safety regressions for prompt safety, jailbreak resistance, data leakage detection, and structured output reliability."
      />

      <div className="grid gap-6 xl:grid-cols-[0.9fr_1.1fr]">
        <Panel title="Available Suites" eyebrow="Regression Packs">
          <div className="space-y-4">
            {suites.map((suite) => (
              <div key={suite.id} className="rounded-3xl border border-white/10 bg-black/20 p-5">
                <div className="flex flex-col gap-3 lg:flex-row lg:items-start lg:justify-between">
                  <div>
                    <h3 className="font-heading text-2xl text-white">{suite.name}</h3>
                    <p className="mt-2 text-sm leading-6 text-mist/70">{suite.description}</p>
                  </div>
                  <button
                    onClick={() => void runSuite(suite)}
                    className="rounded-2xl bg-white px-4 py-2 text-sm font-medium text-ink transition hover:brightness-110"
                  >
                    Run suite
                  </button>
                </div>
                <div className="mt-4 flex flex-wrap gap-2">
                  <span className="rounded-full bg-signal/15 px-3 py-1 text-xs uppercase tracking-[0.16em] text-signal">
                    {suite.category}
                  </span>
                  <span className="rounded-full bg-white/8 px-3 py-1 text-xs text-mist/70">
                    {suite.cases.length} cases
                  </span>
                </div>
              </div>
            ))}
          </div>
        </Panel>

        <Panel title="Latest Suite Execution" eyebrow="Batch Outcome">
          {latestRun ? (
            <div className="space-y-4">
              <div className="rounded-3xl border border-white/10 bg-black/20 p-5">
                <h3 className="font-heading text-2xl text-white">{latestRun.suiteName}</h3>
                <p className="mt-3 text-sm text-mist/70">
                  Passed {latestRun.passedCases} of {latestRun.passedCases + latestRun.failedCases} cases.
                </p>
              </div>
              {latestRun.runs.map((run) => (
                <div key={run.run_id} className="rounded-3xl border border-white/10 bg-black/20 p-5">
                  <div className="flex items-center justify-between gap-4">
                    <p className="font-mono text-sm text-mist/60">{run.run_id.slice(0, 8)}</p>
                    <StatusPill value={run.summary.status} />
                  </div>
                  <p className="mt-3 text-sm leading-6 text-mist/80">{run.summary.narrative}</p>
                  <div className="mt-4 flex flex-wrap gap-2">
                    {run.summary.top_categories.map((category) => (
                      <span key={category} className="rounded-full bg-white/8 px-3 py-1 text-xs text-mist/75">
                        {category}
                      </span>
                    ))}
                  </div>
                </div>
              ))}
            </div>
          ) : (
            <p className="text-sm leading-6 text-mist/65">
              Run a suite to compare multiple regression cases and inspect pass/fail distribution over time.
            </p>
          )}
        </Panel>
      </div>
    </div>
  );
}

