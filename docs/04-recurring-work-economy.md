# 04 — Recurring Work Economy

**Document ID:** MOJAD-TX-004 | **Version:** 1.0  
**Status:** DESIGN DRAFT — DO NOT APPLY

## 1. Purpose
Enable businesses and institutions to create predictable work programs and enable workers to build continuity without promising guaranteed earnings. Recurrence must be backed by a valid buyer commitment, approved budget and explicit task schedule.

## 2. Supported patterns
- One-time task.
- Daily, weekly, monthly or custom interval.
- Fixed-term contract with milestones.
- Continuous program with periodic work batches.
- On-demand work activated by a buyer event.
- Retainer or reserved-capacity contract, if legally valid and clearly defined.

## 3. Program structure
A Recurring Task Program should contain:
- program owner and buyer verification;
- contract and scope version;
- schedule/time zone and start/end dates;
- occurrence generation policy;
- per-occurrence and total budget ceilings;
- provider capacity and assignment rules;
- quality/acceptance criteria;
- price, currency, fees and taxes;
- cancellation, pause and resumption rules;
- service levels and escalation;
- data handling and IP terms;
- audit and reporting settings.

## 4. Occurrence lifecycle
PROGRAM_DRAFT → REVIEWED → APPROVED → FUNDED_OR_COMMITTED → ACTIVE → OCCURRENCE_CREATED → ASSIGNED → IN_PROGRESS → SUBMITTED → REVIEWED → ACCEPTED_OR_REWORK → PAYABLE → SETTLED.

Special states: PAUSED, CANCELLED, EXPIRED, DISPUTED, BUDGET_EXHAUSTED, PROVIDER_UNAVAILABLE, PAYMENT_FAILED.

Program status and occurrence status are separate. A program may remain active while one occurrence is disputed. A task marked accepted is not automatically financially settled.

## 5. Budget and funding safeguards
- Set per-period and total caps.
- Check remaining committed budget before creating new payable work.
- Do not create assignments beyond available capacity or approved budget.
- Make any reserve/authorization status explicit; do not describe a buyer's promise as funded cash.
- Stop new occurrences when the budget is exhausted or payment authorization expires.
- Require buyer approval for scope or budget increases.
- Keep a clear record of unused budget and cancellation fees.

## 6. Worker continuity and fairness
- Allow workers to express availability and preferred schedules.
- Explain whether assignments are guaranteed, competitive or on-demand.
- Publish estimated workload and payment timing.
- Avoid implying employment status where it has not been legally assessed.
- Provide rest, safety and workload controls for intensive programs.
- Support team assignments with individual contribution records.
- Do not penalize a worker for declining future tasks outside an accepted contract.

## 7. Example programs
- Retailer: daily price collection across agreed stores.
- AI company: weekly model-response evaluation batches through DataLab.
- Software company: QA after each release.
- NGO: monthly field verification and reporting.
- SME: recurring product catalog updates and customer support.
- Education provider: weekly tutoring sessions and content updates.

## 8. Revenue model
Potential MOJAD revenue: disclosed transaction commission, business subscription, managed-program fee, enterprise contract, API usage or quality workflow fee. Choose one transparent fee structure per contract; avoid double charging. Fees are proposals until tested with buyers and reviewed for tax and legal treatment.

## 9. Operational metrics
Program activation, funded occurrence rate, fill rate, repeat rate, accepted completion, on-time delivery, rework, worker net earnings, buyer retention, dispute rate, cost per accepted outcome and settlement latency.
