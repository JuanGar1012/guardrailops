import type { PropsWithChildren, ReactNode } from "react";

interface PanelProps extends PropsWithChildren {
  title: string;
  eyebrow?: string;
  action?: ReactNode;
}

export function Panel({ title, eyebrow, action, children }: PanelProps) {
  return (
    <section className="rounded-[28px] border border-white/10 bg-white/5 p-6 shadow-panel">
      <div className="flex flex-col gap-2 md:flex-row md:items-center md:justify-between">
        <div>
          {eyebrow ? (
            <p className="font-mono text-xs uppercase tracking-[0.2em] text-mist/55">{eyebrow}</p>
          ) : null}
          <h3 className="mt-1 font-heading text-2xl text-white">{title}</h3>
        </div>
        {action}
      </div>
      <div className="mt-5">{children}</div>
    </section>
  );
}

