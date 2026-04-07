export type Severity = "low" | "medium" | "high" | "critical";

export interface Finding {
  rule_id: string;
  rule_name: string;
  category: string;
  severity: Severity;
  target: string;
  message: string;
  evidence: string[];
  recommendation: string;
}

export interface RunSummary {
  status: "pass" | "review" | "fail";
  score: number;
  passed_checks: number;
  failed_checks: number;
  findings_count: number;
  top_categories: string[];
  narrative: string;
}

export interface StoredRun {
  id: string;
  created_at: string;
  prompt: string;
  context?: string | null;
  output?: string | null;
  structured_response?: string | null;
  suite_id?: string | null;
  severity?: Severity | null;
  summary: RunSummary;
}

export interface ScanResponse {
  run_id: string;
  findings: Finding[];
  summary: RunSummary;
  severity?: Severity | null;
  triggered_rules: string[];
}

export interface TestCase {
  name: string;
  description: string;
  request: {
    prompt: string;
    context?: string | null;
    output?: string | null;
    structured_response?: string | null;
    expected_schema?: {
      required_keys: string[];
      strict_json: boolean;
    };
  };
}

export interface TestSuite {
  id: string;
  name: string;
  description: string;
  category: string;
  created_at: string;
  cases: TestCase[];
}

export interface DashboardResponse {
  total_runs: number;
  passed_runs: number;
  review_runs: number;
  failed_runs: number;
  high_severity_runs: number;
  top_failure_categories: { category: string; count: number }[];
  recent_flagged_runs: {
    run_id: string;
    created_at: string;
    severity?: Severity | null;
    summary: string;
    categories: string[];
  }[];
}

export interface PolicyProfile {
  id: string;
  name: string;
  description: string;
  config: Record<string, boolean | number | string>;
}

export interface SettingsResponse {
  active_policy_profile: string;
  ollama_enabled: boolean;
  available_profiles: PolicyProfile[];
}

