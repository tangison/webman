---
name: tangison-research
description: Conduct deep, cited multi-source research or auditable code-repository reproduction. Use General Research mode when a decision requires primary-source synthesis with explicit uncertainty and citations, or Repo Reproduction mode when verifying that a repository's documented setup runs and matches its README claims. Do not invoke for quick lookups answerable in one search.
---

# Tangison Research

Two distinct workflows live here. Pick one mode before starting; do not blend them.

## Mode selection

- **General Research mode:** market, technical, regulatory, or comparative questions requiring multi-source synthesis and primary-source citations.
- **Repo Reproduction mode:** verifying that a software or AI/ML repository's README commands run honestly and match documented results.
- **Quick lookups:** handle single facts or simple searches directly without invoking this skill.

## General Research mode

### 1. Scope and depth

Confirm depth when unclear:

- **Quick:** 3 to 5 queries, 5 to 10 sources.
- **Thorough:** 5 to 10 queries across distinct angles, 15 to 25 sources.
- **Exhaustive:** 10+ queries, 25+ sources including primary specs, expert analyses, and contrarian evidence.

### 2. Primary sources first

Trace every factual claim back to primary sources (official documentation, source code, specifications, first-party APIs, statutory filings) rather than secondary blog summaries. Avoid re-fetching URLs already retrieved in full.

Split Thorough and Exhaustive runs across parallel angles: overview and definitions, technical architecture, market/regulatory context, contrarian risks and limitations, and primary specs.

### 3. Deliverable format

Write findings to a single Markdown report:

```markdown
# Deep Research: [Topic]

## Executive Summary
## Key Findings
## Detailed Analysis
## Contrarian Views and Risks
## Open Questions
## Sources
## Rerun Inputs
```

Cite a source URL for every factual claim, flag uncertainty or conflicting data explicitly, and record the exact topic, depth, and constraints under `Rerun Inputs`. Zero em dashes.

## Repo Reproduction mode

Verify the smallest trustworthy target documented in the repository's `README.md`, preferring in order: documented inference or CLI check -> documented evaluation/tests -> partial training/build check -> full run only with explicit user approval.

### Workflow

1. Read `README.md`, manifests, and scripts; record documented commands and candidate targets.
2. State the smallest trustworthy target and why it tests the repo's claims honestly.
3. Configure only the minimal target environment and dependencies required.
4. Run the documented commands verbatim and capture logs.
5. Pause for explicit confirmation before running expensive jobs or altering dataset splits, preprocessing, metrics, or core architecture.

### Patch boundary and outputs

Prefer zero repository edits. Try CLI flags, environment variables, or dependency version pins before patching code. Record every run in a dedicated folder (e.g., `repro_outputs/`) containing:

- `SUMMARY.md`: concise outcome summary.
- `COMMANDS.md`: exact copyable commands run.
- `LOG.md`: observed stdout/stderr, environment versions, failures, and assumptions.
- `COMPARABILITY_REPORT.md`: any deviations from the README protocol and their impact.
- `PATCHES.md`: only if source files changed, detailing what changed and why.

Separate verified observed outputs from source-code inferences throughout.
