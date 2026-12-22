# 06 — MOJAD TASK EXCHANGE™ ↔ MOJAD DataLab Integration Boundary

**Document ID:** MOJAD-TX-006 | **Version:** 1.0  
**Status:** DESIGN DRAFT — DO NOT APPLY

## 1. Executive decision
**Yes: Task Exchange is designed to integrate with MOJAD DataLab. They remain separate bounded domains.**

Task Exchange is the demand, marketplace, commercial agreement and economic coordination layer. DataLab is a specialist Human Intelligence & Data Operations capability for AI/data/research workflows. Task Exchange may route an eligible task to DataLab through a governed adapter when DataLab's API, owner, security, quality model and operational readiness are verified.

This is a proposed target boundary, not evidence that a production DataLab API currently exists.

## 2. Responsibility split
### Task Exchange owns
- buyer discovery and onboarding;
- task/program listing and commercial terms;
- budget/contract commitments;
- worker-facing opportunity discovery;
- application/assignment at marketplace level;
- buyer relationship and customer reporting;
- payment instruction request to the authoritative payment domain;
- overall task outcome and audit trail.

### DataLab owns (when assigned as execution provider)
- specialist data-work project setup;
- annotation/evaluation task design;
- guidelines, examples and calibration;
- worker qualification for data-work roles;
- data-specific assignment and batching;
- annotation/evaluation tools;
- quality sampling, adjudication and domain metrics;
- data deliverable packaging and quality report.

### Shared MOJAD services
Identity, consent, user profile, skills evidence, trust policy, notifications, search, Opportunity Engine, payment ledger, event infrastructure and analytics are reused only through verified interfaces.

## 3. Integration scenarios
1. **Direct DataLab project:** AI company buys a data evaluation program; Task Exchange creates commercial task and routes execution to DataLab.
2. **Marketplace worker pool:** Task Exchange discovers eligible providers; DataLab performs specialist qualification and calibration before access to sensitive datasets.
3. **Quality service:** DataLab returns a versioned quality report and accepted/rejected batch summary.
4. **Recurring program:** Task Exchange creates funded occurrences; DataLab creates batches and returns completion evidence per occurrence.
5. **Creator asset to DataLab:** creator may separately license a dataset/video for a specific annotation or evaluation purpose; asset license must explicitly permit that use.

## 4. Proposed integration contract
A future adapter should support:
- `createProject` / `validateProject`;
- `publishWorkBatch`;
- `requestWorkerQualification`;
- `assignQualifiedWorkers`;
- `submitWorkBatch`;
- `getQualityReport`;
- `requestAdjudication`;
- `cancelOrPauseProject`;
- `getProjectStatus`.

Each request must carry tenant ID, Task Exchange task/program ID, DataLab project/batch ID, contract version, purpose, data classification, consent/license reference, correlation ID and idempotency key. Avoid sharing unnecessary personal data. Use pseudonymous worker references where feasible.

Responses must include provider status, timestamps, version, accepted/rejected counts, quality metrics, evidence references and error codes. Do not transmit raw secrets or payment credentials.

## 5. State mapping
Task Exchange commercial state and DataLab execution state are distinct.

Example:
- Task Exchange: `ASSIGNED`
- DataLab: `PROJECT_CREATED`
- Task Exchange: `IN_PROGRESS`
- DataLab: `BATCH_OPEN`
- Task Exchange: `SUBMITTED`
- DataLab: `QUALITY_REVIEW`
- Task Exchange: `UNDER_REVIEW`
- DataLab: `QUALITY_PASSED` or `ADJUDICATION_REQUIRED`
- Task Exchange: `ACCEPTED`
- Payment domain: `PAYABLE` then `SETTLED` only on authoritative settlement evidence.

A DataLab quality pass does not itself authorize payment unless the buyer contract says that is the acceptance condition and the authorized review process confirms it.

## 6. Worker qualification and fairness
DataLab may assess category-specific qualification, calibration and ongoing quality. Criteria must be job-related, explainable and appealable. A worker's DataLab score must not silently become a universal MOJAD trust score. Keep task-specific quality metrics separate from platform reputation. Avoid opaque exclusion and provide a correction/appeal path.

## 7. Data governance
Before sending data to DataLab, determine controller/processor roles, lawful basis, data minimization, residency, retention, deletion, cross-border transfer, confidentiality, IP, security controls and subprocessor terms. Never send buyer data or creator assets for AI training unless separately authorized.

## 8. Failure and fallback
If DataLab is unavailable, mark the provider workflow as blocked/queued; do not create false completion. Retry safely with idempotency. Manual execution is allowed only through an approved alternate workflow with equivalent quality, privacy and audit controls.

## 9. Go-live gates
No production integration until:
- DataLab owner and authoritative repository/service are identified;
- API and versioning are documented;
- authentication and authorization are verified;
- data-processing and IP terms are approved;
- quality and adjudication rules are tested;
- event/outbox durability and idempotency are verified;
- payment acceptance mapping is approved;
- monitoring, incident response and rollback are defined.

## 10. Non-goals
Do not rebuild DataLab's annotation interface, evaluation engine, qualification engine or quality system inside Task Exchange if those capabilities already exist and are verified. Do not assume that a conceptual DataLab design is a deployed service.
