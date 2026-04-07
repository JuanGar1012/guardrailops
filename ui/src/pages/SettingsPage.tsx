import { useEffect, useState } from "react";

import { PageHeader } from "../components/PageHeader";
import { Panel } from "../components/Panel";
import { getSettings } from "../lib/api";
import type { SettingsResponse } from "../types/api";

export function SettingsPage() {
  const [settings, setSettings] = useState<SettingsResponse | null>(null);

  useEffect(() => {
    void getSettings().then(setSettings);
  }, []);

  return (
    <div className="space-y-6">
      <PageHeader
        eyebrow="Configuration"
        title="Settings & Policy Config"
        description="Review active enterprise policy profiles, optional local model assessor settings, and the effective control toggles that shape scan behavior."
      />

      <div className="grid gap-6 xl:grid-cols-[0.9fr_1.1fr]">
        <Panel title="Runtime Settings" eyebrow="Environment">
          <div className="space-y-4">
            <div className="rounded-3xl border border-white/10 bg-black/20 p-5">
              <p className="text-sm text-mist/60">Active Policy Profile</p>
              <p className="mt-3 font-heading text-3xl text-white">{settings?.active_policy_profile ?? "loading"}</p>
            </div>
            <div className="rounded-3xl border border-white/10 bg-black/20 p-5">
              <p className="text-sm text-mist/60">Ollama Local Review</p>
              <p className="mt-3 font-heading text-3xl text-white">{settings?.ollama_enabled ? "Enabled" : "Disabled"}</p>
            </div>
          </div>
        </Panel>

        <Panel title="Available Policy Profiles" eyebrow="Control Packs">
          <div className="space-y-4">
            {(settings?.available_profiles ?? []).map((profile) => (
              <div key={profile.id} className="rounded-3xl border border-white/10 bg-black/20 p-5">
                <h3 className="font-heading text-2xl text-white">{profile.name}</h3>
                <p className="mt-2 text-sm leading-6 text-mist/70">{profile.description}</p>
                <div className="mt-4 grid gap-3 md:grid-cols-2">
                  {Object.entries(profile.config).map(([key, value]) => (
                    <div key={key} className="rounded-2xl bg-white/5 px-4 py-3">
                      <p className="font-mono text-xs uppercase tracking-[0.16em] text-mist/50">{key}</p>
                      <p className="mt-2 text-sm text-white">{String(value)}</p>
                    </div>
                  ))}
                </div>
              </div>
            ))}
          </div>
        </Panel>
      </div>
    </div>
  );
}

