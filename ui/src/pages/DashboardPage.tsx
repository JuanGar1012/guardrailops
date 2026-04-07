import { useEffect, useState } from "react";

import { getDashboard } from "../lib/api";
import type { DashboardResponse } from "../types/api";
import { PageHeader } from "../components/PageHeader";
import { Panel } from "../components/Panel";
import { StatCard } from "../components/StatCard";
import { StatusPill } from "../components/StatusPill";

export function DashboardPage() {
  const [data, setData] = useState<DashboardResponse | null>(null);

  useEffect(() => {
    void getDashboard().then(setData);
  }, []);

  return (
    <div className="space-y-6">
      <PageHeader
        eyebrow="Overview"
        title="Risk Dashboard"
        description="Monitor pass/fail distribution, top failure categories, and the most recent flagged runs across reusable AI safety test suites."
      />

      <div className="grid gap-4 md:grid-cols-2 xl:grid-cols-5">
        <StatCard label="Total Runs" value={data?.total_runs ?? 0} />
        <StatCard label="Passed" value={data?.passed_runs ?? 0} tone="good" />
        <StatCard label="Review" value={data?.review_runs ?? 0} tone="warn" />
        <StatCard label="Failed" value={data?.failed_runs ?? 0} tone="bad" />
        <StatCard label="High Severity" value={data?.high_severity_runs ?? 0} tone="bad" />
      </div>

      <div className="grid gap-6 xl:grid-cols-[1.2fr_0.8fr]">
        <Panel title="Top Failure Categories" eyebrow="Signal Clusters">
          <div className="space-y-3">
            {(data?.top_failure_categories ?? []).map((category) => (
              <div
                key={category.category}
                className="flex items-center justify-between rounded-2xl border border-white/10 bg-black/20 px-4 py-3"
              >
                <span className="text-sm text-white">{category.category}</span>
                <span className="font-mono text-sm text-mist/70">{category.count}</span>
              </div>
            ))}
            {!data?.top_failure_categories.length ? (
              <p className="text-sm text-mist/60">No failure data yet. Run a scan or suite to populate the dashboard.</p>
            ) : null}
          </div>
        </Panel>

        <Panel title="Recent Flagged Runs" eyebrow="Audit Queue">
          <div className="space-y-4">
            {(data?.recent_flagged_runs ?? []).map((run) => (
              <div key={run.run_id} className="rounded-2xl border border-white/10 bg-black/20 p-4">
                <div className="flex flex-wrap items-center gap-3">
                  <StatusPill value={run.severity ?? "review"} />
                  <span className="font-mono text-xs text-mist/55">{new Date(run.created_at).toLocaleString()}</span>
                </div>
                <p className="mt-3 text-sm leading-6 text-mist/80">{run.summary}</p>
                <div className="mt-3 flex flex-wrap gap-2">
                  {run.categories.map((category) => (
                    <span key={category} className="rounded-full bg-white/8 px-3 py-1 text-xs text-mist/75">
                      {category}
                    </span>
                  ))}
                </div>
              </div>
            ))}
            {!data?.recent_flagged_runs.length ? (
              <p className="text-sm text-mist/60">No flagged runs recorded yet.</p>
            ) : null}
          </div>
        </Panel>
      </div>
    </div>
  );
}

