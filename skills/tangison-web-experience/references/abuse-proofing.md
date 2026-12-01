# Abuse-Proofing and Security Safeguards

Read before implementing any route or endpoint that sends email/SMS, calls a paid third-party API, accepts file uploads, creates accounts, or serves large files. Only add controls for features the project actually has, then run a real test attempting to exceed each limit and record the HTTP response in `PROOF.md`.

## 1. Forms, email, SMS, and lead endpoints

- **Bot mitigation:** Require Cloudflare Turnstile (or equivalent verified challenge) plus a server-checked honeypot field and minimum submission timing check.
- **Rate limiting:** Enforce per-IP and per-identifier (email/phone) sliding-window rate limits (for example, max 5 submissions per 15 minutes per IP) returning HTTP `429` with a `Retry-After` header.
- **Strict schema validation:** Validate field lengths, types, and email/phone formats on the server using a strict schema (e.g., Zod/Valibot); reject unknown fields and strip HTML/CRLF header-injection characters.
- **Idempotency / double-submit guard:** Disable the submit button while in flight and deduplicate identical payloads within a short window.

## 2. Paid AI, search, geocoding, or third-party APIs

- **Server-side proxy only:** Never ship provider keys in client bundles or `NEXT_PUBLIC_*` / `VITE_*` variables.
- **Hard usage quotas & spend caps:** Enforce daily/monthly request budgets per user/session/IP in middleware or edge store and configure hard billing caps in the vendor dashboard.
- **Prompt/input size caps:** Enforce strict byte/token ceilings on user inputs and reject oversized payloads with HTTP `413` or `400` before calling the upstream API.
- **Timeout & circuit breaker:** Bound upstream calls with explicit timeouts (`AbortSignal.timeout`) so slow providers cannot exhaust server workers.

## 3. File uploads

- **Pre-upload & server enforcement:** Limit file size (for example `<= 5 MB` for documents/images), file count, and allowed MIME types.
- **Magic-byte inspection:** Verify actual file signatures on the server rather than trusting `Content-Type` or filename extensions.
- **Safe storage & serving:** Rename files to UUIDs, store outside the executable web root or in private object storage, strip EXIF/metadata on user photos where privacy applies, and serve downloads with `Content-Disposition: attachment` and `X-Content-Type-Options: nosniff`.

## 4. Authentication and account endpoints

- **Brute-force protection:** Rate-limit login, signup, OTP, and password-reset endpoints by IP + account identifier; apply exponential backoff or temporary lockout after repeated failures.
- **Generic responses:** Return identical non-enumerating messages on login failure and password reset (`If an account exists, instructions were sent`).
- **Session & CSRF hygiene:** Use `HttpOnly`, `Secure`, `SameSite=Lax` (or `Strict`) cookies, rotate session tokens on privilege changes, and validate Origin/CSRF tokens on state-changing routes.

## 5. Large files and bandwidth protection

- **CDN & immutable caching:** Serve static media and downloadable PDFs through CDN caching with `Cache-Control` headers and HTTP `Range` support rather than streaming through serverless functions.
- **Prevent hotlink / amplification:** Avoid unauthenticated on-the-fly image-resizing endpoints that accept arbitrary widths/URLs; restrict image transforms to an explicit allowlist of widths and local/approved origins.

## Mandatory verification test

For every active endpoint, execute and record in `PROOF.md`:

1. Oversized / malformed payload test -> expected `400` or `413` with safe JSON error (no stack trace).
2. Rapid burst test exceeding rate limit -> expected `429` with `Retry-After`.
3. Unauthenticated / invalid-token test on protected routes -> expected `401` or `403`.
