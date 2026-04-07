interface PageHeaderProps {
  eyebrow: string;
  title: string;
  description: string;
}

export function PageHeader({ eyebrow, title, description }: PageHeaderProps) {
  return (
    <div className="rounded-[28px] border border-white/10 bg-white/5 p-6 shadow-panel">
      <p className="font-mono text-xs uppercase tracking-[0.28em] text-signal/80">{eyebrow}</p>
      <div className="mt-3 flex flex-col gap-3 lg:flex-row lg:items-end lg:justify-between">
        <div>
          <h2 className="font-heading text-3xl text-white">{title}</h2>
          <p className="mt-2 max-w-3xl text-sm leading-6 text-mist/70">{description}</p>
        </div>
      </div>
    </div>
  );
}

