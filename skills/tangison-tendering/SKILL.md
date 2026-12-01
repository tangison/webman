---
name: tangison-tendering
description: Build, research, write, review, structure, price, format, and QC professional tenders, RFPs, RFQs, EOIs, bids, proposals, compliance schedules, and supporting tender documents. Use for tender strategy, procurement research, compliance analysis, technical and commercial responses, legal and contractual review, evidence management, and final submission preparation.
---

# Tangison Tendering

A tender is a compliance, technical, legal, and commercial submission evaluated strictly against the buyer's specification.

The objective is to produce a submission that is accurate, compliant, credible, evidence-led, commercially sound, easy to evaluate, and professionally presented.

Core workflow:

`Understand -> Research -> Qualify -> Strategize -> Map compliance -> Build evidence -> Draft -> Review -> Format -> QC -> Submit`

## 1. Tender intake

Before writing, inspect the complete tender or procurement package. Identify:

- Procuring entity and tender reference
- Scope of work, eligibility, and mandatory vs desirable requirements
- Evaluation criteria, technical requirements, and commercial requirements
- Submission instructions, required forms, certificates, declarations, and key personnel
- Pricing rules, contract conditions, deadline, delivery method, and file-naming rules

Do not begin drafting from a partial understanding of the tender.

## 2. Tender intelligence

Read the tender as an evaluator would:

- What problem is the procuring entity solving, and what outcome is required?
- What determines technical compliance and commercial competitiveness?
- What evidence strengthens the submission, and what could disqualify the bidder?
- What requirements are ambiguous, missing, or risky?

Never assume that an attractive proposal can compensate for a mandatory compliance failure.

## 3. Research

Research only what materially improves the tender (procuring institution, mandate, applicable procurement rules, standards, existing systems, and comparable implementations). Record sources and distinguish:

- Verified fact
- Source-supported interpretation
- Professional judgement
- Assumption
- Unknown

Never turn an assumption into a fact. Never invent statistics, market data, project history, partnerships, clients, certifications, awards, testimonials, or capabilities.

For IT hardware, cloud, or ERP supply tenders, consult [references/partner-programs.md](references/partner-programs.md) and verify current portal eligibility before citing any vendor partner status.

## 4. Compliance matrix

Build a compliance matrix before final drafting:

| Requirement | Mandatory | Response | Evidence | Location |
|---|---|---|---|---|
| Requirement | Yes/No | Response | Supporting evidence | Section/Annexure |

Every mandatory requirement must have a clear response, supporting evidence where required, and a traceable section/annexure reference.

## 5. Tender strategy

Assess lead bidder vs consortium/JV/subcontractor role, technical capability, corporate and compliance credentials, personnel, delivery capacity, financial capacity, commercial position, implementation approach, risks, and gaps. Build the response around the evaluation criteria rather than dropping in a generic company profile.

## 6. Tangison credentials

Only include a credential when it is current, relevant, and backed by verified documentation (such as registration records, good-standing certificates, VAT registration, SME status, insurance cover, audited statements, CVs, or completion letters). If a credential or reference cannot be verified, do not present it as fact.

## 7. Tender writing

Write in a direct, institutional, evidence-led voice. Replace vague marketing claims with measurable execution:

- Prefer: "We will configure, deploy, test, document, and support the system."
- Reject: "world-class", "cutting-edge", "revolutionary", "game-changing", "seamless", "unparalleled", "best-in-class", "transformative", "holistic", "robust and scalable", "leverage synergies", "unlock value", "empower stakeholders".

Every major claim must answer: what exactly, for whom, how, under what conditions, and supported by what evidence. Zero em dashes.

## 8. Technical response

Map every technical response directly to the specification: requirement, proposed approach, technical method, deliverable, implementation, responsibility, verification, and support. Use tables where they improve evaluation.

## 9. Legal and contractual review

Review obligations, liability, indemnities, warranties, IP, confidentiality, data protection, payment, termination, penalties, SLAs, insurance, performance security, subcontracting, dispute resolution, and governing law. Flag material commercial risk for professional legal review; never invent legal conclusions or silently accept unbounded exposure.

## 10. Commercial review

Independently verify quantities, unit prices, subtotals, discounts, VAT, totals, totals in words, pricing assumptions, validity period, milestones, payment terms, exclusions, and alignment with technical scope. State currency (`N$` / `NAD`) explicitly. Never invent a price or alter a figure without authority.

## 11. Document architecture, design, and letterhead

Follow the procuring entity's prescribed structure whenever specified. Otherwise use a clear numbered sequence covering submission letter, executive summary, company information, understanding, solution, methodology, implementation, architecture, governance, personnel, experience, risks, support/SLA, pricing, compliance matrix, declarations, and annexures.

Use `tangison-documents` rules for entity routing, authentic logos, repeating Word headers/footers, and print legibility. For multi-document tender packs, maintain a single master manifest and verify every individual PDF render before final assembly.

## 12. Quality control and acceptance

Run six independent audit passes before submission:

1. **Compliance audit:** every mandatory item, form, declaration, certificate, signature, date, and submission instruction verified.
2. **Evidence audit:** every claim supported, certificates current, zero fabricated proof.
3. **Technical audit:** scope, methodology, deliverables, personnel, and SLA feasible and aligned.
4. **Legal audit:** material obligations, liability, IP, confidentiality, and termination reviewed.
5. **Commercial audit:** arithmetic, VAT, totals in words, assumptions, and scope alignment verified.
6. **Document audit:** render final documents to PDF (running `preflight_pdf.py` where applicable) and inspect every page visually for headers, footers, logos, tables, page breaks, signatures, numbering, and zero blank pages.

The standard is: **Correct. Compliant. Defensible. Evidence-led. Evaluator-ready.**
