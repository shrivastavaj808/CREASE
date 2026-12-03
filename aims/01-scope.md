# CREASE: AIMS Scope & Context
**Document ID:** AIMS-01 · **Version:** 0.1 · **Date:** 2026-12-03 · **Owner:** <your name>, AIMS Lead Implementer
**ISO/IEC 42001 clauses:** 4.1, 4.2, 4.3

## 1. The AI system
CREASE (Cricket Readiness & Early Alert Support Engine) is a decision-support agent for the medical and
performance staff of a fictional cricket club. It combines bowling workload, training load and wellness data
to give each player a daily readiness band (green / amber / red), the main reasons for it, and a suggested
load change. A qualified staff member approves, edits or rejects every suggestion.

## 2. Our role (Clause 4.1)
- **AI developer/provider:** we design, train and maintain CREASE.
- **AI user (deployer):** the club's medical and performance staff.

## 3. AIMS scope (Clause 4.3)
**In scope:** the CREASE system across its whole lifecycle: data collection and consent, synthetic training
data, risk model, LLM explanation layer, approval workflow, dashboards and monitoring.

**Out of scope (by design):**
- Team selection decisions: CREASE advises on *load*, never on *selection*.
- Medical diagnosis or treatment.
- Any use of player data for contracts, auctions, transfers or player agents.

## 4. External & internal issues (Clause 4.1)
- **Legal:** GDPR Art. 9 (health data is special category data); EU AI Act: possible high-risk under
  Annex III(4) (AI affecting workers); youth safeguarding for academy players under 18.
- **Science:** workload-injury models (e.g. ACWR) are disputed, so outputs are probabilities, not facts.
- **Commercial:** strong club pressure to field star players; franchise auction value depends on fitness.
- **Data:** players may under-report soreness to stay selected; wearable sensors can drop data.

## 5. Interested parties (Clause 4.2)
| Party | What they need from CREASE |
|---|---|
| Players (men's, women's, academy) | Privacy, control of their data, fair treatment, explanations, a way to contest outputs |
| Parents/guardians | Consent and safeguarding for under-18s |
| Medical & performance staff | Accurate, explainable suggestions; final authority |
| Coaches | A clear readiness signal only, no medical detail |
| Club management | Fewer injuries, legal compliance |
| Players' association | Assurance that data isn't used against players |
| Wearable vendor | A clear data processing agreement |
| Regulators (data protection) | Lawful processing, a DPIA |

## 6. Initial risk list (to be expanded into the risk register, AIMS-06)
| ID | Risk |
|---|---|
| R1 | Health data accessed or shared beyond the medical team (privacy breach) |
| R2 | Consent not freely given because of the employer-player power imbalance |
| R3 | Model performs worse for the women's team or academy players (biased training data) |
| R4 | Coaches over-rely on the readiness band (automation bias) |
| R5 | Player can't understand or contest why load was reduced (explainability) |
| R6 | Data used in contract, auction or agent negotiations (function creep) |
| R7 | Missed real risk → injury; false alarm → lost selection |
| R8 | Players game self-reported wellness scores |
| R9 | LLM layer invents medical claims or wording, or is manipulated through free-text notes |
| R10 | Model drift across formats (Test / ODI / T20) and seasons |