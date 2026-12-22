# 08 — API Contracts, Events, Testing & Roadmap

**Document ID:** MOJAD-TX-008 | **Version:** 1.0  
**Status:** DESIGN DRAFT — DO NOT APPLY

## 1. API principles
Use existing MOJAD API gateway, auth middleware, error conventions, pagination, validation and versioning after audit. Proposed resources below are logical contracts, not a mandate to create every endpoint or table.

All write endpoints require verified server-side identity, resource authorization, tenant checks, validation, rate limits, idempotency where applicable and audit records. Never accept client-supplied actor IDs or authoritative financial/trust state.

## 2. Proposed resource families
- Tasks: `/api/v1/tasks`, `/api/v1/tasks/{taskId}`
- Programs: `/api/v1/task-programs`, `/api/v1/task-programs/{programId}/occurrences`
- Applications: `/api/v1/tasks/{taskId}/applications`
- Assignments: `/api/v1/tasks/{taskId}/assignments`
- Deliverables: `/api/v1/assignments/{assignmentId}/deliverables`
- Reviews: `/api/v1/deliverables/{deliverableId}/reviews`
- Disputes: `/api/v1/tasks/{taskId}/disputes`
- Assets: `/api/v1/assets`, `/api/v1/assets/{assetId}`
- Licenses: `/api/v1/assets/{assetId}/licenses`
- Usage: `/api/v1/assets/{assetId}/usage`
- Royalty statements: `/api/v1/creator/royalty-statements`
- Payments: read-only task payment view via authoritative payment service; no direct client settlement mutation.
- DataLab adapter: internal service-to-service contract only, not a public worker API.

## 3. Core entities (logical)
`Task`, `TaskCategory`, `TaskProgram`, `TaskOccurrence`, `TaskBudgetCommitment`, `TaskApplication`, `TaskAssignment`, `TaskDeliverable`, `TaskReview`, `TaskDispute`, `DigitalAsset`, `AssetVersion`, `AssetLicense`, `AssetUsageRecord`, `RevenueAttribution`, `RoyaltyStatement`, `TaskOutcome`, `TaskAuditEvent`, `ProviderExecution`.

Do not create database tables until canonical schema, migration history, DB owner, RLS, roles, backup, rollback and sandbox are verified.

## 4. Example task creation contract
Request fields: `title`, `description`, `categoryId`, `deliverables[]`, `acceptanceCriteria[]`, `eligibility`, `schedule`, `budget`, `currency`, `jurisdiction`, `ipTerms`, `dataClassification`, `deadline`.
Server derives actor and tenant from authenticated session. The server validates category, permissions, buyer status, prohibited activity, budget evidence and required terms. Response includes task ID, version, review status and audit correlation ID. It must not publish automatically if moderation or funding checks are incomplete.

## 5. Events
Potential domain events:
- `task.submitted`
- `task.approved`
- `task.published`
- `task.assigned`
- `task.deliverable.submitted`
- `task.review.completed`
- `task.disputed`
- `task.accepted`
- `program.occurrence.created`
- `asset.published`
- `asset.license.granted`
- `asset.usage.attributed`
- `royalty.statement.created`
- `payment.settled` (published only by authoritative payment domain)

Every event requires version, event ID, source, actor reference, timestamp, correlation ID, idempotency key, provenance and schema validation. Do not produce production events until durable Outbox and event transport are verified. Consumers must be idempotent; retries and dead-letter handling must be observable.

## 6. Test strategy
- Unit: task state machine, pricing, fee disclosure, schedule generation, license checks, royalty formula.
- Contract: API schemas, DataLab adapter, payment adapter, event compatibility.
- Authorization: tenant isolation, buyer/worker/reviewer permissions, server-derived actor.
- Security: upload validation, malicious files, webhook spoofing, replay, IDOR, rate limiting, data leakage.
- Quality: category-specific acceptance, adjudication, reviewer conflicts, appeals.
- Financial: idempotency, partial failure, refund, reconciliation, currency precision, duplicate webhook.
- Privacy: consent, purpose limitation, retention, deletion, export and access revocation.
- End-to-end: create → fund/authorize → assign → deliver → review → payable → provider settlement confirmation.

## 7. Acceptance gates
No implementation is complete without:
- approved source-of-truth mapping and named owners;
- design review and threat model;
- backward-compatible API contracts;
- tests and CI evidence;
- observability and support runbook;
- rollback plan;
- legal/compliance approval where applicable;
- human review and PR approval.

## 8. Phased roadmap (estimates for planning only)
**Phase 0 — Reconciliation & authority:** refresh repository audit; identify existing creator/video, marketplace, profile, Opportunity Engine, DataLab, identity, events, payment and database owners. Resolve malformed paths and branch/CI integrity first.

**Phase 1 — Contract and non-financial prototype:** approved task schemas, static UI prototype, task lifecycle simulation with non-production fixtures, no real payment or production data.

**Phase 2 — Controlled task pilot:** limited category, verified buyer/worker, evidence, review, dispute and reporting. Real funding only after payment/legal gates.

**Phase 3 — Recurring work:** programs, schedules, occurrence budgets, capacity and cancellation safeguards.

**Phase 4 — Creator assets and licensing:** upload through existing media system, rights declaration, paid licensing and revenue statements. No per-view monetization until an actual revenue source and fraud rules exist.

**Phase 5 — DataLab adapter:** only after DataLab API, ownership, privacy, quality and event contracts are verified.

**Phase 6 — Scale and partner ecosystem:** country-by-country availability, enterprise APIs, approved providers, localization and resilience.

## 9. Required decision register
Before implementation decide: initial pilot country/category; buyer verification level; worker classification model; commission and fee schedule; refund/revision policy; creator license defaults; content moderation policy; DataLab service owner/API; authoritative payment service; supported provider/currency matrix; data retention; legal owner; support/dispute owner.

All decisions remain `PROPOSED` until approved and recorded.
