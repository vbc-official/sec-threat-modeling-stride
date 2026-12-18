#!/usr/bin/env python3
"""Python runner and input validator for sec-threat-modeling-stride."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "151",
  "slug": "sec-threat-modeling-stride",
  "title": "Systematic Architecture Threat Modeling Using STRIDE",
  "description": "Conducts structured software architecture threat modeling using the STRIDE methodology to identify spoofing, tampering, repudiation, information disclosure, denial of service, and elevation of privilege risks across trust boundaries.",
  "category": "Cybersecurity & AppSec",
  "language": "en",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Architecture Diagram or Spec",
      "detail": "System components, protocols, ports, and third-party services in Mermaid, Markdown, or text form."
    },
    {
      "field": "Asset & Data Classification",
      "detail": "Inventory of sensitive data (PII, credentials, payment tokens, IP) and where each is stored or processed."
    },
    {
      "field": "Trust Boundaries & Actors",
      "detail": "List of user roles, service identities, external callers, and network/privilege boundaries."
    },
    {
      "field": "Deployment Environment",
      "detail": "Cloud provider, runtime (Kubernetes, serverless, VM), and existing perimeter controls."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Decompose the System into a DFD",
      "actions": [
        "Map all external entities, processes, data stores, and data flows using clear component identifiers.",
        "Draw explicit trust boundaries separating untrusted internet clients, DMZ/edge proxies, internal services, and privileged data stores."
      ]
    },
    {
      "stepTitle": "Enumerate Assets and Entry Points",
      "actions": [
        "Catalog every API endpoint, webhook, message queue, admin interface, and scheduled job exposed across a boundary.",
        "Assign a sensitivity tier (Public, Internal, Confidential, Restricted) to each data store and payload."
      ]
    },
    {
      "stepTitle": "Apply STRIDE Per Element and Crossing",
      "actions": [
        "Evaluate each trust-boundary crossing for Spoofing (identity forgery), Tampering (payload/state modification), and Repudiation (missing audit trail).",
        "Evaluate each process and data store for Information Disclosure (leakage), Denial of Service (resource exhaustion), and Elevation of Privilege (authz bypass)."
      ]
    },
    {
      "stepTitle": "Score Risk and Define Mitigations",
      "actions": [
        "Rate each threat by likelihood and impact (Critical, High, Medium, Low) and document existing compensating controls.",
        "Specify concrete engineering mitigations (e.g., mTLS, HMAC verification, RBAC checks, rate limits, field-level encryption) with owner and target milestone."
      ]
    },
    {
      "stepTitle": "Convert Threats into Security Test Cases",
      "actions": [
        "Write abuse-case acceptance criteria and automated integration tests for every Critical and High threat.",
        "Schedule a threat-model delta review whenever a new trust boundary, data store, or auth mechanism is introduced."
      ]
    }
  ],
  "rules": [
    "STRIDE Mapping Rule: External Entities -> S, R; Processes -> S, T, R, I, D, E; Data Stores -> T, R, I, D; Data Flows -> T, I, D.",
    "Trust Boundary Rule: Any data crossing from a lower-trust zone to a higher-trust zone requires explicit authentication, authorization, and schema validation.",
    "Risk Prioritization: Risk Score = Likelihood (1-5) x Impact (1-5); any score >= 15 blocks production release until mitigated or formally accepted by security leadership."
  ],
  "pitfalls": [
    "Creating a threat model once at project kickoff and never updating it after architecture changes.",
    "Listing generic threats like 'hacker attacks API' instead of tying each threat to a specific DFD flow and trust boundary.",
    "Ignoring internal service-to-service trust boundaries by assuming the private VPC network is completely safe."
  ],
  "checklist": [
    "Versioned Data Flow Diagram (DFD) with numbered trust boundaries and asset classifications.",
    "STRIDE Threat Register table with Threat ID, Category, Affected Flow, Severity, Mitigation, and Status.",
    "Linked security test cases or Jira/GitHub tickets for all unresolved High and Critical findings.",
    "Sign-off record from Engineering Lead and Security Reviewer."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def export_markdown_report(payload: Dict[str, Any], out_path: Path) -> None:
    """Write a complete Markdown audit and checklist report to disk."""
    validation = validate_payload(payload)
    sections = [
        render_runbook(payload),
        "",
        "## Readiness Assessment",
        f"- Ready: {validation['ready']}",
        f"- Readiness Score: {validation['readinessPercent']}%",
        f"- Missing Fields: {', '.join(validation['missingFields']) or 'None'}",
        "",
        "## Key Rules & Guardrails",
    ]
    for rule in SKILL_SPEC["rules"]:
        sections.append(f"- {rule}")
    sections.append("")
    sections.append("## Common Pitfalls")
    for pitfall in SKILL_SPEC["pitfalls"]:
        sections.append(f"- {pitfall}")
    out_path.write_text("\n".join(sections) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
