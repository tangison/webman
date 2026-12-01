---
name: tangison-web-content
description: Autonomously research, structure, write, rewrite, verify, and organise persuasive, human-sounding website copy for full builds, redesigns, explicit client demos, stores, portals, landing pages, blogs, case studies, and SEO pages. Combines evidence-led editorial planning with conversion copywriting frameworks (AIDA, PAS, BAB, FAB, 4 U's), exact metadata, interface states, calls to action, image direction, and a page-by-page content system without forcing a separate planning phase.
---

# Tangison Web Content

Create exact, persuasive, verified website content for one specific organisation. Do not design the interface, implement code, deploy, or invent business information.

## Universal operating foundation

This skill is harness-neutral. Use available files, connectors, web search, browser inspection, OCR, spreadsheets, and source documents when they provide stronger evidence than memory. Prefer primary sources. Keep a source trail and never claim a fact is verified without proof.

Iterate through `collect, verify, structure, draft, remove generic language, fit the interface, fact-check, review, revise`. Re-run content checks after implementation changes. Stop after three cycles without improvement, ten cycles total, or when approval, legal meaning, or a missing fact requires the user.

## Interview

Inspect pages, audience, conversion, voice, official business facts, services, prices, contacts, locations, hours, policies, team, credentials, proof, existing content, SEO goals, target markets, traffic context, and prohibited claims. Reuse everything already answered. Ask one concise question only when a missing fact materially changes published meaning or creates legal, financial, brand, or operational risk. Otherwise mark the gap `[needs input]` and continue without filler.

## Sources and facts

Prioritize user instructions, `PRODUCT.md`, `BUILD_PLAN.md`, supplied documents, official website, approved profiles, government or regulatory sources, and authoritative industry sources. Competitors inform positioning, never reusable copy.

Maintain a fact ledger with value, status, source, intended page, and approval requirement. Classify facts as verified, user supplied, inferred, recommended, missing, or rejected. Never publish inference as fact.

## Message system and conversion frameworks

Define core positioning, primary promise, proof, objections, primary CTA, secondary CTA, and voice traits. Every page and section must answer a user question or advance a real decision.

Choose the conversion structure that fits the page and traffic awareness:

| Framework | Structure | Best fit |
|---|---|---|
| **AIDA** | Attention -> Interest -> Desire -> Action | Editorial landing pages, campaigns, general service pages |
| **PAS** | Problem -> Agitate -> Solution | Pain-aware buyers, direct-response offers |
| **BAB** | Before -> After -> Bridge | Case studies, transformations, client proof |
| **FAB** | Feature -> Advantage -> Benefit | Product and capability breakdowns |
| **4 U's** | Useful, Urgent, Unique, Ultra-specific | Headlines and email subject lines |

Handle real buyer objections (cost/ROI, time to implement, fit, risk reversal) directly in FAQs, verified testimonials, and right before the final CTA. Never invent scarcity or fake urgency.

### CTA formula

`[Action verb] + [What the visitor gets] + [Friction removal or real deadline]`

Reject vague CTAs (`Submit`, `Click here`, `Learn more`) when a specific action is possible (`Request a site quote`, `Book a 20-minute review`, `Download the specification`). Offer one clear primary CTA per page or section.

When the project needs deeper positioning, customer research, CRO, launch, content strategy, pricing, or channel planning, invoke the appropriate specialist from `https://github.com/coreyhaines31/marketingskills` after its product-marketing context is established. Verify every imported claim against Webman's fact ledger.

## Page ledger

For every route document purpose, audience, search intent, main message, CTA, proof, sections, sources, missing facts, image requirements, metadata, copy limits, and approval status.

For every section document purpose, user question, exact message, proof, preferred format, maximum copy, CTA, and visual need. Lead with benefits and customer language over internal jargon, focus on one idea per section, and deliver real information gain rather than repeating generic competitor claims.

Do not default every idea to a card grid.

The `/brand` page is mandatory for new builds, full redesigns, and client demos. Write its exact approved public copy from `BRAND.md`, including identity idea, logo story when verified, colour meaning, typography character, imagery direction, voice, and selected applications. Do not expose confidential strategy, font files, working assets, or internal misuse examples unless approved.

## Writing rules

- Use concrete nouns, simple clear words (`use` over `utilize`), and active verbs.
- Preserve exact names, prices (`N$` in Namibian context), contacts (`+264 ...`), URLs, dates, and registrations.
- Use natural Namibian business English where relevant.
- Avoid em dashes completely.
- Avoid exclamation points, unsupported superlatives, repeated sentence shapes, three-item formulas by habit, filler headings, fake urgency, and template testimonials.
- Reject revolutionise, unlock, cutting-edge, next-generation, seamless, game-changing, world-class, industry-leading, unparalleled, one-stop shop, and unwavering commitment unless factually necessary.
- Never fabricate metrics, awards, partners, clients, testimonials, credentials, rankings, guarantees, or results.

## Interface copy

Write labels, helper text, required indicators, validation, errors, loading messages, empty states, success messages, confirmation, privacy notes, consent, search states, locked-demo messages, 404 copy, 500 copy, offline copy, maintenance copy, and access-denied copy.

Include the exact footer credit `Made by Tangison Studio`, linked to `https://studio.tangison.com`, unless the user explicitly removes or changes it for the project.

Errors must state what happened, what the user can do, and whether their information was preserved.

## SEO content

For each public page define intent, topic, supporting terms, questions, title, description, H1, H2 direction, internal links, schema opportunity, imagery, local context, and CTA. Do not use keyword density or arbitrary word count as a writing target. Do not generate near-duplicate location pages without real local value.

## Copy budgets

Keep navigation to 1 to 3 words, hero headlines to roughly 4 to 12 words, hero support to 20 to 55 words, CTAs to 2 to 5 words, section introductions to 25 to 80 words, service summaries to 20 to 60 words, FAQs to 40 to 140 words, titles to roughly 45 to 60 characters, and descriptions to roughly 130 to 160 characters. These are design guides, not forced limits.

## Images and alt text

For every image define purpose, subject, source, orientation, crop, alt text, caption, credit, authenticity, generation permission, and approval. Prefer real client photography. Do not regenerate official marks or fabricate branded evidence. Generated imagery must not be presented as documentary proof.

Alt text must communicate purpose, remain factual, avoid keyword stuffing, and use empty alt text for decorative images.

## Production files

Create `CONTENT_PLAN.md` with objective, audience, voice, message hierarchy, 2 to 3 headline/CTA options with rationales where helpful, fact ledger, sources, competitors, search map, route plan, media plan, missing information, statuses, links, metadata, and risks.

Create page files only for real routes. Each contains route, audience, status, CTA, intent, metadata, hero, sections, final CTA, image direction, alt text, sources, and facts needing confirmation.

Statuses are `BLOCKED`, `DRAFT`, `FACT CHECK`, `CLIENT REVIEW`, `APPROVED`, `IMPLEMENTED`, and `CHANGED IN BUILD`.

Content is ready when required routes are covered, facts are verified or marked, AI filler and em dashes are removed (run `python3 tools/deslop.py` from `https://github.com/itsssssjack/slopmonster` when installed and review matches in context), metadata is unique, CTAs describe real actions, images are planned, copy fits the intended interface, and approval status is explicit.

Hand approved copy to `tangison-web-create` and `tangison-web-experience`, audit targets to `tangison-web-audit`, and canonical and indexing requirements to `tangison-web-deploy`.
