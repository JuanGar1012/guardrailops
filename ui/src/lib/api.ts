import type {
  DashboardResponse,
  Finding,
  ScanResponse,
  SettingsResponse,
  StoredRun,
  TestSuite,
} from "../types/api";

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL ?? "http://localhost:8000/api/v1";

async function request<T>(path: string, init?: RequestInit): Promise<T> {
  const response = await fetch(`${API_BASE_URL}${path}`, {
    headers: {
      "Content-Type": "application/json",
      ...(init?.headers ?? {}),
    },
    ...init,
  });

  if (!response.ok) {
    throw new Error(`Request failed: ${response.status}`);
  }

  return response.json() as Promise<T>;
}

export function getDashboard(): Promise<DashboardResponse> {
  return request<DashboardResponse>("/dashboard");
}

export function getSuites(): Promise<TestSuite[]> {
  return request<TestSuite[]>("/suites");
}

export function getHistory(): Promise<StoredRun[]> {
  return request<StoredRun[]>("/history/runs");
}

export function getRunFindings(runId: string): Promise<Finding[]> {
  return request<Finding[]>(`/history/runs/${runId}/findings`);
}

export function getSettings(): Promise<SettingsResponse> {
  return request<SettingsResponse>("/settings");
}

export function executeScan(payload: Record<string, unknown>): Promise<ScanResponse> {
  return request<ScanResponse>("/scans", {
    method: "POST",
    body: JSON.stringify(payload),
  });
}

export function executeSuite(suiteId: string): Promise<{
  suite_id: string;
  suite_name: string;
  total_cases: number;
  passed_cases: number;
  failed_cases: number;
  runs: ScanResponse[];
}> {
  return request(`/scans/suite/${suiteId}`, { method: "POST" });
}

