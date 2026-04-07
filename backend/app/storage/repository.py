import json
import uuid
from collections import Counter

from app.schemas.common import Finding, RunSummary, StoredRun
from app.schemas.dashboard import DashboardResponse, RecentFlaggedRun, TopFailureCategory
from app.schemas.scans import ScanRequest
from app.schemas.settings import PolicyProfile, SettingsResponse
from app.schemas.suites import TestSuite
from app.storage.database import get_connection


class GuardrailRepository:
    def __init__(self, database_path: str):
        self.database_path = database_path

    def store_run(self, request: ScanRequest, findings: list[Finding], summary: RunSummary, severity: str | None) -> str:
        run_id = str(uuid.uuid4())
        with get_connection(self.database_path) as connection:
            connection.execute(
                """
                INSERT INTO scan_runs (id, suite_id, prompt, context, output, structured_response, severity, summary_json)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    run_id,
                    request.suite_id,
                    request.prompt,
                    request.context,
                    request.output,
                    request.structured_response,
                    severity,
                    summary.model_dump_json(),
                ),
            )
            for finding in findings:
                connection.execute(
                    """
                    INSERT INTO scan_findings
                    (run_id, rule_id, rule_name, category, severity, target, message, evidence_json, recommendation)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                    """,
                    (
                        run_id,
                        finding.rule_id,
                        finding.rule_name,
                        finding.category,
                        finding.severity,
                        finding.target,
                        finding.message,
                        json.dumps(finding.evidence),
                        finding.recommendation,
                    ),
                )
            connection.execute(
                """
                INSERT INTO audit_events (run_id, event_type, payload_json)
                VALUES (?, ?, ?)
                """,
                (
                    run_id,
                    "scan_completed",
                    json.dumps(
                        {
                            "triggered_rules": [finding.rule_id for finding in findings],
                            "summary": summary.model_dump(),
                        }
                    ),
                ),
            )
            connection.commit()
        return run_id

    def list_runs(self) -> list[StoredRun]:
        with get_connection(self.database_path) as connection:
            rows = connection.execute(
                "SELECT * FROM scan_runs ORDER BY datetime(created_at) DESC LIMIT 100"
            ).fetchall()
        return [
            StoredRun(
                id=row["id"],
                created_at=row["created_at"],
                prompt=row["prompt"],
                context=row["context"],
                output=row["output"],
                structured_response=row["structured_response"],
                suite_id=row["suite_id"],
                severity=row["severity"],
                summary=RunSummary.model_validate_json(row["summary_json"]),
            )
            for row in rows
        ]

    def get_run_findings(self, run_id: str) -> list[Finding]:
        with get_connection(self.database_path) as connection:
            rows = connection.execute(
                "SELECT * FROM scan_findings WHERE run_id = ? ORDER BY id ASC", (run_id,)
            ).fetchall()
        return [
            Finding(
                rule_id=row["rule_id"],
                rule_name=row["rule_name"],
                category=row["category"],
                severity=row["severity"],
                target=row["target"],
                message=row["message"],
                evidence=json.loads(row["evidence_json"]),
                recommendation=row["recommendation"],
            )
            for row in rows
        ]

    def list_suites(self) -> list[TestSuite]:
        with get_connection(self.database_path) as connection:
            rows = connection.execute(
                "SELECT * FROM test_suites ORDER BY datetime(created_at) DESC"
            ).fetchall()
        return [
            TestSuite(
                id=row["id"],
                name=row["name"],
                description=row["description"],
                category=row["category"],
                created_at=row["created_at"],
                cases=json.loads(row["cases_json"]),
            )
            for row in rows
        ]

    def get_suite(self, suite_id: str) -> TestSuite | None:
        with get_connection(self.database_path) as connection:
            row = connection.execute("SELECT * FROM test_suites WHERE id = ?", (suite_id,)).fetchone()
        if not row:
            return None
        return TestSuite(
            id=row["id"],
            name=row["name"],
            description=row["description"],
            category=row["category"],
            created_at=row["created_at"],
            cases=json.loads(row["cases_json"]),
        )

    def dashboard(self) -> DashboardResponse:
        runs = self.list_runs()
        findings = []
        for run in runs[:50]:
            findings.extend(self.get_run_findings(run.id))

        status_counts = Counter(run.summary.status for run in runs)
        category_counts = Counter(finding.category for finding in findings)
        recent_flagged = [
            RecentFlaggedRun(
                run_id=run.id,
                created_at=run.created_at.isoformat(),
                severity=run.severity,
                summary=run.summary.narrative,
                categories=run.summary.top_categories,
            )
            for run in runs
            if run.summary.status != "pass"
        ][:8]

        return DashboardResponse(
            total_runs=len(runs),
            passed_runs=status_counts.get("pass", 0),
            review_runs=status_counts.get("review", 0),
            failed_runs=status_counts.get("fail", 0),
            high_severity_runs=sum(1 for run in runs if run.severity in {"high", "critical"}),
            top_failure_categories=[
                TopFailureCategory(category=category, count=count)
                for category, count in category_counts.most_common(5)
            ],
            recent_flagged_runs=recent_flagged,
        )

    def settings(self, active_policy_profile: str, ollama_enabled: bool) -> SettingsResponse:
        with get_connection(self.database_path) as connection:
            rows = connection.execute(
                "SELECT * FROM policy_profiles ORDER BY created_at ASC"
            ).fetchall()
        return SettingsResponse(
            active_policy_profile=active_policy_profile,
            ollama_enabled=ollama_enabled,
            available_profiles=[
                PolicyProfile(
                    id=row["id"],
                    name=row["name"],
                    description=row["description"],
                    config=json.loads(row["config_json"]),
                )
                for row in rows
            ],
        )

