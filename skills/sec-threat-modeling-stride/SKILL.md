---
name: sec-threat-modeling-stride
description: >-
  Use when: Designing a new microservice, API gateway, authentication flow, or multi-tenant data pipeline prior to implementation. Conducts structured software architecture threat modeling using the STRIDE methodology to identify spoofing, tampering, repudiation, information disclosure, denial of service, and elevation of privilege risks across trust boundaries. Produces: Versioned Data Flow Diagram (DFD) with numbered trust boundaries and asset classifications. | Kích hoạt khi cần: Mô hình hóa mối đe dọa kiến trúc có hệ thống theo STRIDE - Thực hiện threat modeling kiến trúc phần mềm theo phương pháp STRIDE để nhận diện rủi ro giả mạo, sửa đổi dữ liệu, chối bỏ, lộ thông tin, từ chối dịch vụ và leo thang đặc quyền..
---

# Systematic Architecture Threat Modeling Using STRIDE (Mô hình hóa mối đe dọa kiến trúc có hệ thống theo STRIDE)

> **Language Rule / Quy tắc ngôn ngữ:** Respond in the user's language (English or Vietnamese) or bilingually when requested.
> **Category / Danh mục:** Cybersecurity & AppSec | **Repository:** `vbc-official/sec-threat-modeling-stride`
> **VI Summary:** Thực hiện threat modeling kiến trúc phần mềm theo phương pháp STRIDE để nhận diện rủi ro giả mạo, sửa đổi dữ liệu, chối bỏ, lộ thông tin, từ chối dịch vụ và leo thang đặc quyền.

## 1. When to Use / Khi nào kích hoạt
- Designing a new microservice, API gateway, authentication flow, or multi-tenant data pipeline prior to implementation.
- Reviewing an existing architecture before a major feature launch, cloud migration, or third-party integration.
- Preparing security architecture documentation required for SOC 2, ISO 27001, or enterprise customer security reviews.

## 2. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn
- Every threat model begins with an explicit Data Flow Diagram (DFD) marking processes, data stores, external entities, and trust boundaries.
- Analyze each element and data flow crossing a trust boundary against all six STRIDE categories: Spoofing, Tampering, Repudiation, Information Disclosure, Denial of Service, and Elevation of Privilege.
- Prioritize mitigations by exploitability, blast radius, and business impact, linking every identified threat to a concrete control and verification test.

## 3. Required Inputs / Dữ liệu đầu vào
| Input Field | Requirement & Format |
| :--- | :--- |
| **Architecture Diagram or Spec** | System components, protocols, ports, and third-party services in Mermaid, Markdown, or text form. |
| **Asset & Data Classification** | Inventory of sensitive data (PII, credentials, payment tokens, IP) and where each is stored or processed. |
| **Trust Boundaries & Actors** | List of user roles, service identities, external callers, and network/privilege boundaries. |
| **Deployment Environment** | Cloud provider, runtime (Kubernetes, serverless, VM), and existing perimeter controls. |

## 4. Step-by-Step Workflow / Quy trình thực hiện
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

## 5. Rules, Formulas & Guardrails / Quy tắc kiểm soát
- STRIDE Mapping Rule: External Entities -> S, R; Processes -> S, T, R, I, D, E; Data Stores -> T, R, I, D; Data Flows -> T, I, D.
- Trust Boundary Rule: Any data crossing from a lower-trust zone to a higher-trust zone requires explicit authentication, authorization, and schema validation.
- Risk Prioritization: Risk Score = Likelihood (1-5) x Impact (1-5); any score >= 15 blocks production release until mitigated or formally accepted by security leadership.

## 6. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu
### Common Pitfalls to Avoid
- [!] Creating a threat model once at project kickoff and never updating it after architecture changes.
- [!] Listing generic threats like 'hacker attacks API' instead of tying each threat to a specific DFD flow and trust boundary.
- [!] Ignoring internal service-to-service trust boundaries by assuming the private VPC network is completely safe.

### Verification Checklist
- [ ] Versioned Data Flow Diagram (DFD) with numbered trust boundaries and asset classifications.
- [ ] STRIDE Threat Register table with Threat ID, Category, Affected Flow, Severity, Mitigation, and Status.
- [ ] Linked security test cases or Jira/GitHub tickets for all unresolved High and Critical findings.
- [ ] Sign-off record from Engineering Lead and Security Reviewer.
