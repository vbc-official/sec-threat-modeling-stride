# Systematic Architecture Threat Modeling Using STRIDE (Mô hình hóa mối đe dọa kiến trúc có hệ thống theo STRIDE)

> **Category / Danh mục:** Cybersecurity & AppSec | **Repository:** `vbc-official/sec-threat-modeling-stride` | **License:** MIT

- **EN:** Conducts structured software architecture threat modeling using the STRIDE methodology to identify spoofing, tampering, repudiation, information disclosure, denial of service, and elevation of privilege risks across trust boundaries.
- **VI:** **Mô hình hóa mối đe dọa kiến trúc có hệ thống theo STRIDE** - Thực hiện threat modeling kiến trúc phần mềm theo phương pháp STRIDE để nhận diện rủi ro giả mạo, sửa đổi dữ liệu, chối bỏ, lộ thông tin, từ chối dịch vụ và leo thang đặc quyền.

---

## 1. Overview & Core Capabilities / Tổng quan & Chức năng

This bilingual SEO skill equips AI agents and practitioners with a complete, repeatable execution workflow for **Systematic Architecture Threat Modeling Using STRIDE** (**Mô hình hóa mối đe dọa kiến trúc có hệ thống theo STRIDE**):
1. **Input Schema Enforcement / Kiểm tra đầu vào:** Validates 4 required input fields before execution begins.
2. **Structured 5-Step Workflow / Quy trình 5 bước chuẩn:** Guides execution from discovery and standards checks through final deliverable generation.
3. **Guardrails & Quality Gate / Kiểm soát chất lượng:** Enforces domain rules, highlights common failure modes, and provides a 4-item verification checklist.

## 2. When to Use & Sample Prompts / Khi nào sử dụng & Câu lệnh mẫu

- Designing a new microservice, API gateway, authentication flow, or multi-tenant data pipeline prior to implementation.
- Reviewing an existing architecture before a major feature launch, cloud migration, or third-party integration.
- Preparing security architecture documentation required for SOC 2, ISO 27001, or enterprise customer security reviews.

**Sample Prompts (EN / VI):**
- *"Use `sec-threat-modeling-stride` to execute Systematic Architecture Threat Modeling Using STRIDE for my current project."*
- *"Áp dụng skill `sec-threat-modeling-stride` (Mô hình hóa mối đe dọa kiến trúc có hệ thống theo STRIDE) cho dự án hiện tại và xuất checklist nghiệm thu."*
- *"Generate the required input template and verification checklist for Systematic Architecture Threat Modeling Using STRIDE."*

## 3. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn

- Every threat model begins with an explicit Data Flow Diagram (DFD) marking processes, data stores, external entities, and trust boundaries.
- Analyze each element and data flow crossing a trust boundary against all six STRIDE categories: Spoofing, Tampering, Repudiation, Information Disclosure, Denial of Service, and Elevation of Privilege.
- Prioritize mitigations by exploitability, blast radius, and business impact, linking every identified threat to a concrete control and verification test.

## 4. Required Inputs / Dữ liệu đầu vào

| Input Field | Requirement & Format |
| :--- | :--- |
| **Architecture Diagram or Spec** | System components, protocols, ports, and third-party services in Mermaid, Markdown, or text form. |
| **Asset & Data Classification** | Inventory of sensitive data (PII, credentials, payment tokens, IP) and where each is stored or processed. |
| **Trust Boundaries & Actors** | List of user roles, service identities, external callers, and network/privilege boundaries. |
| **Deployment Environment** | Cloud provider, runtime (Kubernetes, serverless, VM), and existing perimeter controls. |

**Sample JSON Payload (`input.json`):**
```json
{
  "Architecture Diagram or Spec": "<System components, protocols, ports, and third-p>",
  "Asset & Data Classification": "<Inventory of sensitive data (PII, credentials, p>",
  "Trust Boundaries & Actors": "<List of user roles, service identities, external>",
  "Deployment Environment": "<Cloud provider, runtime (Kubernetes, serverless,>"
}
```

## 5. Step-by-Step Workflow / Quy trình thực hiện từng bước

### Step 1: Decompose the System into a DFD
  - Map all external entities, processes, data stores, and data flows using clear component identifiers.
  - Draw explicit trust boundaries separating untrusted internet clients, DMZ/edge proxies, internal services, and privileged data stores.

### Step 2: Enumerate Assets and Entry Points
  - Catalog every API endpoint, webhook, message queue, admin interface, and scheduled job exposed across a boundary.
  - Assign a sensitivity tier (Public, Internal, Confidential, Restricted) to each data store and payload.

### Step 3: Apply STRIDE Per Element and Crossing
  - Evaluate each trust-boundary crossing for Spoofing (identity forgery), Tampering (payload/state modification), and Repudiation (missing audit trail).
  - Evaluate each process and data store for Information Disclosure (leakage), Denial of Service (resource exhaustion), and Elevation of Privilege (authz bypass).

### Step 4: Score Risk and Define Mitigations
  - Rate each threat by likelihood and impact (Critical, High, Medium, Low) and document existing compensating controls.
  - Specify concrete engineering mitigations (e.g., mTLS, HMAC verification, RBAC checks, rate limits, field-level encryption) with owner and target milestone.

### Step 5: Convert Threats into Security Test Cases
  - Write abuse-case acceptance criteria and automated integration tests for every Critical and High threat.
  - Schedule a threat-model delta review whenever a new trust boundary, data store, or auth mechanism is introduced.

## 6. Rules, Formulas & Guardrails / Quy tắc & Định mức kiểm soát

- STRIDE Mapping Rule: External Entities -> S, R; Processes -> S, T, R, I, D, E; Data Stores -> T, R, I, D; Data Flows -> T, I, D.
- Trust Boundary Rule: Any data crossing from a lower-trust zone to a higher-trust zone requires explicit authentication, authorization, and schema validation.
- Risk Prioritization: Risk Score = Likelihood (1-5) x Impact (1-5); any score >= 15 blocks production release until mitigated or formally accepted by security leadership.

## 7. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu

### Common Pitfalls to Avoid
- [!] Creating a threat model once at project kickoff and never updating it after architecture changes.
- [!] Listing generic threats like 'hacker attacks API' instead of tying each threat to a specific DFD flow and trust boundary.
- [!] Ignoring internal service-to-service trust boundaries by assuming the private VPC network is completely safe.

### Verification Checklist
- [ ] Versioned Data Flow Diagram (DFD) with numbered trust boundaries and asset classifications.
- [ ] STRIDE Threat Register table with Threat ID, Category, Affected Flow, Severity, Mitigation, and Status.
- [ ] Linked security test cases or Jira/GitHub tickets for all unresolved High and Critical findings.
- [ ] Sign-off record from Engineering Lead and Security Reviewer.

## 8. Installation & Repository Layout / Hướng dẫn Cài đặt & Cấu trúc Kho

### Quick Install / Cài đặt nhanh
```bash
git clone https://github.com/vbc-official/sec-threat-modeling-stride.git
```

- **Antigravity Plugin:** Copy this repository into `%USERPROFILE%\.gemini\config\plugins\sec-threat-modeling-stride` (Windows) or `~/.gemini/config/plugins/sec-threat-modeling-stride` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** Copy `skills/sec-threat-modeling-stride/` into `.agents/skills/sec-threat-modeling-stride` or `.claude/skills/sec-threat-modeling-stride`.

### Repository Layout / Cấu trúc tệp
```text
sec-threat-modeling-stride/
├── SKILL.md                              # Bilingual EN/VI agent instruction specification
├── skills/sec-threat-modeling-stride/SKILL.md         # Plugin-compatible skill path
├── plugin.json                           # Antigravity plugin manifest
├── README.md                             # Bilingual EN/VI user & SEO guide
└── assets/icon.svg
```

## License / Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
