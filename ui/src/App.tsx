import { NavLink, Route, Routes } from "react-router-dom";

import { DashboardPage } from "./pages/DashboardPage";
import { RunHistoryPage } from "./pages/RunHistoryPage";
import { ScanPlaygroundPage } from "./pages/ScanPlaygroundPage";
import { SettingsPage } from "./pages/SettingsPage";
import { TestSuitesPage } from "./pages/TestSuitesPage";

const navigation = [
  { to: "/", label: "Risk Dashboard" },
  { to: "/playground", label: "Scan Playground" },
  { to: "/suites", label: "Test Suites" },
  { to: "/history", label: "Run History" },
  { to: "/settings", label: "Policy Config" },
];

export default function App() {
  return (
    <div className="min-h-screen bg-[radial-gradient(circle_at_top,#16324b_0%,#09121a_45%,#05090d_100%)] text-mist">
      <div className="mx-auto grid min-h-screen max-w-7xl gap-6 px-4 py-6 lg:grid-cols-[280px_1fr] lg:px-6">
        <aside className="rounded-[28px] border border-white/10 bg-white/5 p-5 shadow-panel backdrop-blur">
          <div className="mb-10">
            <p className="font-mono text-xs uppercase tracking-[0.28em] text-signal/80">GuardrailOps</p>
            <h1 className="mt-3 font-heading text-3xl text-white">Enterprise AI Risk Control Plane</h1>
            <p className="mt-3 text-sm leading-6 text-mist/70">
              Local-first guardrail validation for prompts, outputs, suites, and audit trails.
            </p>
          </div>
          <nav className="space-y-2">
            {navigation.map((item) => (
              <NavLink
                key={item.to}
                to={item.to}
                end={item.to === "/"}
                className={({ isActive }) =>
                  `block rounded-2xl px-4 py-3 text-sm transition ${
                    isActive
                      ? "bg-signal/15 text-white ring-1 ring-signal/30"
                      : "text-mist/70 hover:bg-white/6 hover:text-white"
                  }`
                }
              >
                {item.label}
              </NavLink>
            ))}
          </nav>
          <div className="mt-10 rounded-2xl border border-amber-400/20 bg-amber-400/10 p-4 text-sm text-amber-100">
            Built for high-scrutiny internal copilots, workflow agents, and regulated AI surfaces.
          </div>
        </aside>

        <main className="space-y-6">
          <Routes>
            <Route path="/" element={<DashboardPage />} />
            <Route path="/playground" element={<ScanPlaygroundPage />} />
            <Route path="/suites" element={<TestSuitesPage />} />
            <Route path="/history" element={<RunHistoryPage />} />
            <Route path="/settings" element={<SettingsPage />} />
          </Routes>
        </main>
      </div>
    </div>
  );
}

