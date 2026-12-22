# 07 — Payments, Trust, Safety & Governance

**Document ID:** MOJAD-TX-007 | **Version:** 1.0  
**Status:** DESIGN DRAFT — DO NOT APPLY

## 1. Financial authority
Task Exchange must not create a competing wallet, balance, ledger, escrow or settlement system. It requests authorized financial actions from the existing payment domain after that domain's owner, schema, transaction semantics, provider adapters, reconciliation and production status are verified.

## 2. Distinct financial concepts
- Price/quote: proposed amount.
- Contract commitment: buyer's accepted obligation under terms.
- Budget reservation: internal commitment record; not necessarily cash.
- Provider authorization: payment provider confirms authorization where supported.
- Custody/escrow: regulated or contractually controlled holding arrangement; never claim availability without legal/provider authority.
- Payable: acceptance conditions satisfied and payment instruction approved.
- Settlement: authoritative evidence that funds transferred/cleared.
- Refund/chargeback: separate financial workflow.

## 3. Payment lifecycle
`CREATED → PENDING → AUTHORIZED → PAYABLE → SETTLEMENT_PENDING → SETTLED`
Failure paths: `FAILED`, `CANCELLED`, `REFUND_PENDING`, `REFUNDED`, `DISPUTED`, `EXPIRED`.

Task state and payment state must remain separate. A completed task is not proof of settlement. A submitted transaction is not proof of settlement.

## 4. Supported payment strategy
Potential rails include Pi where official integration and settlement are verified, plus authorized bank, mobile money, card and other compliant providers. Availability depends on country, provider, currency, account eligibility and legal requirements. Do not make Pi mandatory for non-Pi users. Do not imply Pi payroll, escrow, conversion or custody unless verified and authorized.

Currencies may include USD, EUR, GBP, ZMW, BIF, KES, TZS, NGN, ZAR and Pi only where supported. Store currency and amount exactly; conversion requires a trusted rate source, timestamp, rounding policy and user disclosure.

## 5. Ledger and reconciliation requirements
The authoritative financial system must record immutable transaction identifiers, provider references, amount, currency, fees, payer/payee references, idempotency key, state transitions, timestamps, refunds, chargebacks and settlement evidence. Reconcile provider statements/webhooks with internal records. Corrections must be compensating entries, not silent balance edits.

## 6. Trust and verification layers
- Account and identity verification.
- Buyer/business verification and payment-risk review.
- Task legitimacy and prohibited-task screening.
- Worker qualification and category-specific evidence.
- Deliverable provenance and quality review.
- Asset ownership and licensing verification.
- Payment authorization and settlement verification.
- Fraud, collusion, duplicate work and manipulation detection.
- Dispute, appeal and human review.

A profile badge, Pi identity, follower count or AI prediction is not proof of every other form of trust. Distinguish verified facts, user claims, provider attestations and AI-generated risk signals.

## 7. Security controls
Server-side identity and resource authorization; tenant isolation; least privilege; secure file uploads; malware scanning; signed expiring access links; encryption in transit/at rest; secret management; rate limits; abuse detection; audit logs; webhook signature verification; idempotency; backup and incident response. Never trust client-supplied actor IDs, payment states, royalty amounts, trust scores or review decisions.

## 8. Disputes and worker protection
Provide clear deadlines, evidence requirements, independent reviewer assignment, conflict-of-interest checks, reasoned decisions, appeals and preservation of relevant records. Protect workers from arbitrary rejection, scope changes, non-payment, harassment and retaliation. Protect buyers from fabricated work, IP infringement and fraud.

## 9. Legal and policy review
Assess per country and category: employment classification, minimum wage and working time, tax, privacy, cross-border transfer, consumer rights, payment licensing, sanctions, advertising disclosure, copyright, AI/data rights, professional licensing, child safety and regulated services. A global product design does not authorize global operation.

## 10. Rewards and incentives
MOJAD Points or rewards must be backed by a documented funding source, approved budget, liability treatment, expiry/refund rules and anti-fraud controls. Do not promise rewards funded by future growth or unverified treasury balances.
