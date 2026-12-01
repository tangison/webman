---
name: tangison-scraping
description: Build and run ethical, resilient Python web scrapers and crawlers using Scrapling (Fetcher, DynamicFetcher, StealthyFetcher, and Spider). Use when a project deliverable requires a repeatable scraper, data-migration pipeline, or multi-page extraction script with adaptive selectors, response caching, robots.txt compliance, and RAG-ready Markdown or structured exports. Do not use for one-off web lookups inside chat.
---

# Tangison Scraping

Use this skill when building an actual scraper, spider, or repeatable extraction pipeline as a software deliverable. For one-off lookups during research or planning, use built-in search/fetch tools directly.

## 1. Choose the lightest fetcher tier

Escalate only when the target site requires it:

1. **`Fetcher`:** fast HTTP requests with browser TLS fingerprint/header impersonation and HTTP/3 support. Default choice for static or SSR pages.
2. **`DynamicFetcher`:** Playwright Chromium/Chrome automation for client-rendered JS sites where data is absent from initial HTML.
3. **`StealthyFetcher`:** fingerprint spoofing for targets enforcing active bot challenges. Use only as a last resort when lighter tiers fail and scraping is authorized.

For multi-page crawls, use Scrapling's `Spider` (`start_urls`, async `parse()`, `Request`/`Response`) rather than hand-rolled loops so concurrency caps, per-domain throttling, pause/resume, and streaming work reliably.

## 2. Resilience and debugging discipline

- **Adaptive selectors:** use `auto_save=True` on the initial capture and `adaptive=True` on subsequent runs so layout changes do not silently break extraction.
- **Development response caching:** cache captured HTML/responses locally during parser iteration and test against the cached fixtures rather than hammering the live target server.
- **Built-in backoff and retry:** rely on Scrapling's blocked-request detection and AutoThrottle instead of arbitrary fixed `sleep()` loops.

## 3. Ethics, compliance, and rate limits

- **Honor `robots.txt` (`robots_txt_obey`)** by default, including `Crawl-delay` and `Request-rate` directives, unless an explicit authorized exception exists.
- Review target Terms of Service before large-scale extraction.
- Never scrape behind login walls or paywalls without explicit account-holder authorization.
- Never republish copyrighted articles, images, or proprietary datasets wholesale; extract structured facts or authorized RAG inputs with source attribution.
- Throttle deliberately so extraction never degrades the target site.

## 4. Export and completeness

- Use built-in exporters (`to_json()`, `to_jsonl()`, `to_csv()`, `to_xml()`) or `page.markdown()` / `SiteToMarkdownSpider` for clean Markdown pipelines.
- Deliver complete, runnable scraper scripts and tests for every requested field and target (zero placeholder selectors or omitted code).
- Verify target extraction against real fixtures and record evidence in `PROOF.md`.

## 5. Setup reference

```bash
pip install "scrapling[fetchers]"
scrapling install
```

Optional extras: `scrapling[ai]` (MCP), `scrapling[rag]`, `scrapling[shell]`, `scrapling[all]`.
