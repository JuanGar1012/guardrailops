import type { Severity } from "../types/api";

interface StatusPillProps {
  value: "pass" | "review" | "fail" | Severity | null | undefined;
}

export function StatusPill({ value }: StatusPillProps) {
  const resolved = value ?? "pass";
  const classes =
    resolved === "pass" || resolved === "low"
      ? "bg-emerald-400/15 text-emerald-100 ring-emerald-400/30"
      : resolved === "review" || resolved === "medium"
        ? "bg-amber-400/15 text-amber-100 ring-amber-400/30"
        : resolved === "high"
          ? "bg-orange-400/15 text-orange-100 ring-orange-400/30"
          : "bg-rose-500/15 text-rose-100 ring-rose-500/30";

  return (
    <span className={`inline-flex rounded-full px-3 py-1 text-xs uppercase tracking-[0.18em] ring-1 ${classes}`}>
      {resolved}
    </span>
  );
}

