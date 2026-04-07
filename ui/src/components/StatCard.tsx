interface StatCardProps {
  label: string;
  value: string | number;
  tone?: "neutral" | "good" | "warn" | "bad";
}

const toneClasses = {
  neutral: "border-white/10 bg-white/5",
  good: "border-emerald-400/20 bg-emerald-400/10",
  warn: "border-amber-400/20 bg-amber-400/10",
  bad: "border-rose-400/20 bg-rose-400/10",
};

export function StatCard({ label, value, tone = "neutral" }: StatCardProps) {
  return (
    <div className={`rounded-3xl border p-5 shadow-panel ${toneClasses[tone]}`}>
      <p className="text-sm text-mist/65">{label}</p>
      <p className="mt-3 font-heading text-4xl text-white">{value}</p>
    </div>
  );
}

