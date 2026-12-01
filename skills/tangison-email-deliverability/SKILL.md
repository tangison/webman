---
name: tangison-email-deliverability
description: Diagnose and fix email landing in spam or the Gmail Promotions tab, and configure authenticated custom-domain sending (Cloudflare Email Routing, Gmail Send Mail As, Brevo SMTP or API, Google Workspace). Use whenever a project or client needs SPF, DKIM, DMARC alignment, custom-domain email setup, warm-up guidance, or transactional email API integration.
---

# Tangison Email Deliverability

Goal: configure mail sent from a custom domain to pass SPF, DKIM, and DMARC with domain alignment, then build sender reputation steadily.

## 1. Identify the sending path first

Confirm which path applies before giving instructions (ask one concise question if unknown):

| Path | Signed as | Outcome |
|---|---|---|
| Free Gmail SMTP (`smtp.gmail.com`) via "Send mail as" | `gmail.com` | DKIM misaligned, DMARC fails, lands in spam |
| Google Workspace | User's custom domain | Aligned (paid) |
| Brevo SMTP relay or API | User's custom domain (once authenticated) | Aligned (free tier available) |
| Cloudflare Email Routing | Receiving/forwarding only | Cannot send outbound mail; pair with a sender |

Never recommend free Gmail SMTP as a DMARC-aligned custom-domain sender. If a project uses Cloudflare Email Service, consult the pinned `cloudflare/skills` (`cloudflare-email-service`) skill alongside this guide.

## 2. Diagnostic order

1. **Sender domain verification:** Verify the domain in the sending provider (e.g., Brevo requires verification TXT, DKIM, and DMARC records). "Pending" status is the most common root cause of spam placement.
2. **Single SPF TXT record:** Never publish two separate `v=spf1` TXT records on the same host; merge all `include:` mechanisms into one record using the exact values shown in the provider dashboard.
3. **DMARC record present:** Start safely with `v=DMARC1; p=none; rua=mailto:<address>` so reporting works without blocking legitimate mail during rollout.
4. **Header verification:** Send a test email to `mail-tester.com` or inspect raw headers in Gmail (`Show original`) and confirm `PASS` for SPF, DKIM, and DMARC.
5. **Aligned From address:** Confirm the `From` header domain matches the authenticated domain.
6. **Cloudflare proxy state:** Ensure CNAME records for DKIM are set to **DNS only** (grey cloud), not proxied.

## 3. Inbox placement and domain warm-up

- **Promotions tab:** Driven by heavy HTML, multiple images, button CTAs, tracking links, and banner signatures. Transactional or personal mail in plain text (or minimal HTML with a text signature) places more reliably in Primary.
- **New-domain warm-up:** Warm up over 2 to 3 weeks: start with 5 to 10 real plain-text emails per day to recipients likely to reply, then scale to 20 to 30 per day. Avoid bulk or cold sends until authentication passes and warm-up is established.

## 4. Brevo configuration notes

### SMTP (for Gmail "Send mail as")

- Host: `smtp-relay.brevo.com`, port `587`, TLS.
- Use the SMTP login and **SMTP key** (distinct from the Brevo API key).
- Keep 2-Step Verification enabled on the Google account.

### Transactional API (application code)

- Base URL: `https://api.brevo.com/v3`, authenticating with the `api-key` header.
- Sanity check: `GET /v3/account`.
- Send endpoint: `POST /v3/smtp/email` (`sender`, `to`, `subject`, `htmlContent` or `textContent`).
- Store API and SMTP keys strictly in environment variables or secret stores. Never commit them to source control or echo them in logs or chat.
- Confirm any additional endpoints against `https://developers.brevo.com` before implementing.

## 5. Google Workspace alternative

Verify domain ownership, replace forwarding MX records with Google MX records (only one MX set may exist), merge a single SPF record (`v=spf1 include:_spf.google.com ~all`), enable DKIM in Google Admin (`Apps -> Google Workspace -> Gmail -> Authenticate email`), and publish DMARC.

## 6. Verification rules

- Use exact DNS record values from the live provider dashboard; never guess DKIM selectors or verification tokens from memory.
- Record live DNS lookup evidence and header-test results (`SPF PASS`, `DKIM PASS`, `DMARC PASS`) in `PROOF.md` before signing off on `tangison-web-deploy`.
