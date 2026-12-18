import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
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
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
