#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="151"
SKILL_SLUG="sec-threat-modeling-stride"
REPO_URL="https://github.com/vbc-official/sec-threat-modeling-stride.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Architecture Diagram or Spec" "System components, protocols, ports, and third-party services in Mermaid, Markdown, or text form."
  printf '  - %s: %s\n' "Asset & Data Classification" "Inventory of sensitive data (PII, credentials, payment tokens, IP) and where each is stored or processed."
  printf '  - %s: %s\n' "Trust Boundaries & Actors" "List of user roles, service identities, external callers, and network/privilege boundaries."
  printf '  - %s: %s\n' "Deployment Environment" "Cloud provider, runtime (Kubernetes, serverless, VM), and existing perimeter controls."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Versioned Data Flow Diagram (DFD) with numbered trust boundaries and asset classifications."
  printf '%s\n' "2. [ ] STRIDE Threat Register table with Threat ID, Category, Affected Flow, Severity, Mitigation, and Status."
  printf '%s\n' "3. [ ] Linked security test cases or Jira/GitHub tickets for all unresolved High and Critical findings."
  printf '%s\n' "4. [ ] Sign-off record from Engineering Lead and Security Reviewer."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
