---
name: tangison-client-handover
description: Build the Tangison Studio client handover pack (Digital Foundation Pack) upon project completion, including a closeout summary, signed reference letter, company profile, brand kit summary, hosting and support notes, renewal schedule in N$, launch verification results, and track-specific Startup or Refresh marketing guides. Delivered as branded PDFs and editable Word documents in Namibian context.
---

# Tangison Client Handover

Build a clear, complete post-launch Digital Foundation Pack grounded in the client's actual shipped build and verified facts.

## 1. Intake gate (confirm before generating)

Confirm or collect:

- Client name, industry, contact details, signatory name, and title
- Track: **Startup** or **Refresh**
- Scope actually delivered (website, marketing assets, strategy, integrations)
- Agreed or intended next phase
- Site architecture: static or dynamic (database, admin, CMS)
- Hosting owner: Tangison-hosted (default) or client self-hosted
- Location of the site build's verified brand assets (tokens, SVG logos, fonts, imagery)
- Signature handling: supplied signature image or clean blank signature line

Mark any missing detail `TO CONFIRM` or ask one concise question. Never invent client details, metrics, or scopes.

## 2. Branding discipline

- Lead exclusively with the client's verified brand assets from the finished site build (CSS tokens, `/brand`, `/assets`). Never impose Tangison styling onto client handover documents.
- Include Tangison attribution only as a restrained `Prepared by Tangison Studio` credit line unless requested otherwise.
- If verified brand assets cannot be found, stop and request them rather than redrawing logos or guessing hex values.

## 3. Core handover deliverables

1. **Project closeout:** delivered scope checklist with sign-off block.
2. **Reference letter:** one page on the client's letterhead (see Section 5).
3. **Company profile:** generated via `tangison-magazine` (or `tangison-documents` when flow-text is requested).
4. **Brand kit one-pager:** exact tokens, colours, typography, and logo rules pulled from `BRAND.md` and the build.
5. **Hosting and maintenance note:** for Tangison-hosted static sites, one concise paragraph covering hosting, maintenance, and change requests; for self-hosted sites, an asset and credential transfer inventory naming where logins live (never include plaintext passwords or secret values).
6. **Renewal and running-cost schedule:** itemized in `N$` (domain, hosting, SSL, email) with verified dates or clearly labelled estimates.
7. **Support terms:** confirmed warranty window, change-request process, and response targets.
8. **Incident quick-reference ("If this happens, do this"):** site unreachable, form delivery failure, or email bounce steps.
9. **Launch audit summary:** measured SEO, accessibility, performance, analytics, and form verification results from `PROOF.md`.
10. **Baseline scorecard and 90-day next steps:** real baseline metrics (`not measured` if unavailable, never fabricated).

**Conditional technical docs:** Include an editor/admin user guide and technical runbook **only** when the site is dynamic (CMS, database, admin panel) or client self-hosted. Omit them for Tangison-hosted static sites.

## 4. Track additions

- **Startup track:** verified Namibian business compliance checklist (BIPA, NamRA, Social Security Commission, municipal licences, each verified via primary sources), 90-day WhatsApp-first marketing plan in `N$`, WhatsApp Business and Google Business Profile setup guide, one-page monthly marketing rhythm, and editable office templates (letterhead, business cards, quote, invoice, flyer, email signature).
- **Refresh track:** marketing and local SEO audit (`tangison-web-audit` + `coreyhaines31/marketingskills` / `squirrelscan/skills`), verified competitor snapshot, quick wins, 30/60/90-day refresh plan, and one-page monthly rhythm.

## 5. Reference letter requirements

- One page on the client's letterhead using the client's build branding.
- Written from the client's perspective confirming the exact delivered scope and stated next-phase intention, with zero unapproved statistics or praise.
- Signature block with name, title, company, date, and either the exact supplied signature image or a clean blank signature line (never imitate or generate a signature).
- Issue only after client approval of the wording.

## 6. Format, writing, and QC

- Output branded PDFs (inspected via `skills/tangison-documents/scripts/preflight_pdf.py` and visual review) plus editable `.docx` files for the reference letter and reusable office templates (consulting `anthropics/skills` `docx` where helpful).
- Use `N$` currency, `+264` phone numbers, plain owner-friendly English, zero em dashes, and zero AI cliches.
- Confirm every `.docx` opens cleanly and every PDF page passes visual inspection before delivery.
