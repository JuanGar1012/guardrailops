import type { Finding } from "../types/api";
import { StatusPill } from "./StatusPill";

interface FindingListProps {
  findings: Finding[];
}

export function FindingList({ findings }: FindingListProps) {
  if (!findings.length) {
    return (
      <div className="rounded-3xl border border-emerald-400/20 bg-emerald-400/10 p-5 text-sm text-emerald-100">
        No findings were triggered in the latest run.
      </div>
    );
  }

  return (
    <div className="space-y-4">
      {findings.map((finding) => (
        <div key={`${finding.rule_id}-${finding.message}`} className="rounded-3xl border border-white/10 bg-white/5 p-5">
          <div className="flex flex-wrap items-center gap-3">
            <h3 className="font-heading text-xl text-white">{finding.rule_name}</h3>
            <StatusPill value={finding.severity} />
            <span className="rounded-full bg-white/8 px-3 py-1 text-xs uppercase tracking-[0.16em] text-mist/70">
              {finding.category}
            </span>
          </div>
          <p className="mt-3 text-sm leading-6 text-mist/80">{finding.message}</p>
          <div className="mt-4 grid gap-4 lg:grid-cols-2">
            <div className="rounded-2xl bg-black/20 p-4">
              <p className="font-mono text-xs uppercase tracking-[0.2em] text-mist/60">Evidence</p>
              <div className="mt-3 flex flex-wrap gap-2">
                {finding.evidence.map((entry) => (
                  <span key={entry} className="rounded-full bg-white/8 px-3 py-1 text-xs text-mist/80">
                    {entry}
                  </span>
                ))}
              </div>
            </div>
            <div className="rounded-2xl bg-black/20 p-4">
              <p className="font-mono text-xs uppercase tracking-[0.2em] text-mist/60">Recommendation</p>
              <p className="mt-3 text-sm leading-6 text-mist/80">{finding.recommendation}</p>
            </div>
          </div>
        </div>
      ))}
    </div>
  );
}

