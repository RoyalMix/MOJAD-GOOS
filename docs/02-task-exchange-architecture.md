# 02 — MOJAD TASK EXCHANGE™: System Architecture

**Document ID:** MOJAD-TX-002 | **Version:** 1.0  
**Status:** DESIGN DRAFT — DO NOT APPLY

## 1. Architectural position
Task Exchange is a domain-level marketplace and workflow orchestrator inside MOJAD GOOS. It must reuse shared infrastructure and must not become a second identity, Opportunity Engine, trust engine, wallet, payment ledger, creator platform or video platform.

## 2. Logical layers
### Experience layer
- Worker / freelancer dashboard.
- Business Task Command Center.
- Creator Asset Studio.
- Task discovery and detail pages.
- Provider / specialist portal.
- Admin, moderation and dispute workbench.
- Mobile-responsive and Pi Browser-compatible experiences where supported.

### Task Exchange domain
- Task Registry: task definitions, categories, requirements and versions.
- Demand & Program Manager: buyer needs, recurring programs, budgets and schedules.
- Marketplace Discovery: search, filters and listing state.
- Application & Assignment: proposals, selection, capacity and contracts.
- Delivery & Evidence: submissions, file references, attestations and revision history.
- Review & Acceptance: criteria, reviewers, quality outcomes and appeal triggers.
- Disputes & Resolution: independent review, evidence preservation and outcomes.
- Commercial Terms: price, fees, service levels, IP and cancellation terms.

### Asset and creator domain
- Asset Registry: metadata, ownership claim, version, provenance and rights.
- License Manager: permitted use, territory, duration, audience, exclusivity and sublicensing.
- Usage & Revenue Attribution: qualifying usage and payer-linked revenue.
- Royalty Statement: transparent calculation and payable status.
Reuse existing Creator/Video/Shorts/Courses systems if they are authoritative and suitable. Do not duplicate storage or media delivery.

### Shared MOJAD services
- Existing Identity and authorization.
- Existing Personal Opportunity Asset / profile.
- Existing Opportunity Engine and Opportunity Graph.
- Existing Trust, verification and reputation.
- Existing notifications, communications and search.
- Existing payment orchestration and ledger, if verified.
- DataLab adapter for specialized human-intelligence projects.
- Analytics, audit, observability and governance.

## 3. Key boundaries
- Task Exchange owns task/program lifecycle and commercial agreement records.
- DataLab owns its specialized data-work execution, annotation/evaluation protocols and domain-specific quality workflow when accepted as the execution provider.
- Creator/Media owns content storage, playback and creator publishing if those systems are authoritative.
- Payment domain owns financial state, ledger and settlement evidence.
- Identity domain owns authentication and stable account identity.
- Opportunity Engine owns opportunity ranking/matching logic after capability and authority verification.
- MOJAD Trust owns shared verification policy; category-specific reviewers supply evidence.

## 4. High-level flow
1. Buyer creates a need, task, recurring program or asset commission.
2. Task Exchange validates completeness, eligibility, budget evidence and terms.
3. Risk and moderation checks determine whether it can be published.
4. Opportunity Engine may rank eligible workers/providers; users retain choice and explanations.
5. Buyer and provider agree scope, deliverables, acceptance criteria, fees, IP and payment conditions.
6. Work is delivered and evidence recorded.
7. Relevant reviewer or DataLab quality workflow evaluates the deliverable.
8. Acceptance/revision/dispute state is recorded.
9. Payment domain receives an authorized payable instruction only after contractual conditions are met.
10. Settlement evidence is reconciled; outcome and reputation signals update through approved interfaces.

## 5. Deployment topology
Use modular services or bounded modules according to verified existing deployment topology. Do not introduce microservices solely for appearance. Prefer a modular monolith if that is the current safe architecture; extract services only when scale, ownership, security or independent lifecycle justifies it.

## 6. Resilience
- External provider failure must not corrupt Task Exchange state.
- Use timeouts, retries with backoff, circuit breakers and explicit provider-unavailable states.
- Never retry non-idempotent financial operations without idempotency protection.
- Preserve task and evidence history when an adapter is unavailable.
- Manual fallback must be permissioned and auditable.

## 7. Tenant and authorization model
Every organization-owned task, budget, contract, deliverable and report must be scoped to an organization/tenant. Authorization must be server-side and resource-specific. A client-supplied actor ID, organization ID, reviewer ID or payment state is never authoritative.

## 8. Observability
Track correlation IDs across task, DataLab, media, review and payment workflows. Logs must avoid secrets and unnecessary personal data. Record domain audit events for all state transitions, permissions, rights changes and financial instructions.

## 9. Architecture decisions requiring approval
Before implementation, identify owners and evidence for identity, profile, Opportunity Engine, creator/media, trust, DataLab, events/outbox, database, storage, payment ledger, deployment and legal/compliance. Unknown ownership or missing production evidence is a blocker, not permission to invent a replacement.
