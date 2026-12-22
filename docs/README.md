# MOJAD TASK EXCHANGE™ — Architecture Pack v1.0

**Repository target:** `RoyalMix/MOJAD-GOOS`  
**Proposed branch:** `docs/task-exchange-architecture-v1`  
**Proposed directory:** `docs/architecture/task-exchange/`  
**Status:** DESIGN DRAFT — DO NOT APPLY  
**Implementation authorization:** Not granted  
**Prepared:** 2026-12-22

## Documents
1. `01-vision-and-product-principles.md` — product definition, outcomes and differentiation.
2. `02-task-exchange-architecture.md` — system boundaries, modules and data flows.
3. `03-task-categories-and-utilities.md` — task taxonomy, utility catalog and acceptance standards.
4. `04-recurring-work-economy.md` — recurring demand, programs, budgets and worker continuity.
5. `05-digital-assets-and-royalties.md` — creator uploads, ownership, licensing and recurring revenue.
6. `06-datalab-integration-boundary.md` — Task Exchange ↔ DataLab responsibilities and contracts.
7. `07-payments-trust-and-governance.md` — settlement, trust, privacy, safety and compliance.
8. `08-api-and-implementation-roadmap.md` — API resource contracts, events, tests and phased delivery.

## How to use
- Review these documents against the current `main` branch and the current Source of Truth Register.
- Keep all implementation claims labelled `VERIFIED`, `PARTIAL`, `NOT FOUND`, `NOT VERIFIED`, `BLOCKED`, or `PROPOSED`.
- Do not interpret these specifications as proof that a feature exists.
- Do not create duplicate identity, Opportunity Engine, wallet, payment ledger, creator, video, marketplace, or DataLab services. Reconcile existing capabilities first.
- Do not create migrations, change RLS, alter payments, enable escrow/custody, deploy, or change production without the relevant owner approvals and evidence.
- Lovable and Bolt must implement against approved GitHub contracts, not create competing sources of truth.

## Current repository evidence observed during preparation
- `main` HEAD inspected: `9df73fbbfd689fb61554f24716aadfed484711a6`.
- Root `ENGINEERING_DISCIPLINE.md`, `AGENTS.md`, `MOJAD_GOOS_COPILOT_AGENT_CONSTITUTION.md`, `MOJAD_GOOS_AGENT_WORKFLOW.md`, `MOJAD_GOOS_DEFINITION_OF_DONE.md`, and `MOJAD_GOOS_SOURCE_OF_TRUTH.md` were read.
- `docs/CREATOR-ECONOMY.md` exists but is only a short outline mentioning Shorts, Streams, Referrals, Sponsorships and Pi Rewards; it is not evidence of a complete creator monetization engine.
- Personal Opportunity Asset strategy and capability matrix exist; the latter is an older audit snapshot and must be refreshed.
- The repository tree contains malformed/concatenated paths and one-byte placeholders. This architecture pack therefore avoids modifying existing paths and must be added on a separate reviewed branch once branch-write permissions and path integrity are resolved.
- No verified production DataLab API, creator royalty ledger, recurring task scheduler, or production settlement flow was established by this documentation review.

## Governing principles
Truth over speed. Evidence over assumption. Reuse over duplication. User consent and ownership. Payment settlement is not inferred from payment initiation. Content views are not automatically payable. No guaranteed income claims.
