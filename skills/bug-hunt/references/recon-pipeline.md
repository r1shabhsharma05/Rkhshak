# Recon Pipeline — maximize the attack surface, then map it

## Phase 1: Recon — goal: find what others missed

**Wide approach (initial sweep):** subdomain enumeration → DNS resolution → HTTP probing → port scan → tech detection.

**Deep approach (targeted):** search-engine dorks → JavaScript download → hidden parameter discovery → API mapping.

| What you find | Next action |
|---|---|
| Live subdomains with a tech stack | Phase 2 (mapping) |
| Known software (CMS, issue tracker, wiki) | Check CVEs + default credentials immediately |
| Cloud resources (storage buckets, realtime databases) | Test permissions (read / write / list) as an anonymous user |
| Nothing after 5 minutes on a host | Skip, try the next host |

**Subdomains:** passive sources first (no detection), then resolve, then probe live hosts and fingerprint the stack. Watch for shadow IT and dev/staging environments — they are usually weaker than production and often in scope.

**URLs:** archive sources (forgotten endpoints live in archives) → active crawl (including JavaScript-rendered pages) → deduplicate. Old URLs are the highest-yield recon artifact: endpoints removed from the UI still answer.

**JavaScript:** download every bundle, extract URLs and API paths, search for secrets — and verify any secret actually works before treating it as a finding (an unverified key is a rumour, not a leak). Source maps (`.js.map` files) reconstruct original source; check for them. See `injection.md` for source-leak testing.

**Ports:** fast top-1000 sweep first, then a full sweep only on interesting hosts. An open admin panel, database port, or debug port is a finding's front door.

**Known-software scan:** match the detected stack against known CVEs first, then takeover checks (dangling DNS records pointing at dead services — act immediately when one is confirmed, they get claimed fast).

**Dorks:** custom per-target search queries find what automation misses — file types, error strings, admin paths, exposed documents on the target's own domains.

## Phase 2: Mapping — goal: understand the app like its developer does

Checklist — every box answered before phase 3 starts on that surface:

- [ ] All endpoints mapped (proxy sitemap + JavaScript analysis)
- [ ] Auth model identified (cookie, JWT, OAuth, SAML, API key?)
- [ ] Business-critical flows found (payment, registration, password reset, data export)
- [ ] JavaScript files downloaded and analysed for hidden routes, secrets, logic
- [ ] Roles and permissions identified (user, admin, API keys, service accounts)
- [ ] "Weird" behaviours noted (naming anomalies, error differences, timing differences)

| What you find | Next action |
|---|---|
| JavaScript with interesting code | Taint analysis: trace sink back to source |
| OAuth / SAML authentication | `auth-session.md` checklists |
| API with ID parameters | `access-control.md` — IDOR |
| Complex business logic (payment, coupon) | `business-logic.md` |
| `postMessage` listeners | `injection.md` — DOM section |

**Hidden parameters:** brute-force parameter names on interesting endpoints, mine archives for parameter names, and watch cache headers — parameters that change cached responses are parameters the server reads. A parameter that appears in one endpoint's JSON (`debug`, `discount_rate`, `is_admin`) is worth trying on sibling endpoints.

**Shadow / zombie APIs:** enumerate the full API version history — `v1` / `v2` / `beta` / legacy paths, header-based and subdomain-based versioning. Pull and diff every version's schema: old versions keep old auth. Undocumented endpoints found in JavaScript are in scope until the scope document says otherwise. See `api-security.md`.

**Subdomain takeover:** a subdomain whose DNS points at a service that no longer exists (or was never claimed) can be claimed by an attacker and served as the trusted domain — including for OAuth callbacks and cookies. Confirm the dangling record, confirm the service is claimable, then report; a record pointing at a live service is not a finding.

## Session-end checklist

- [ ] Proxy project files saved
- [ ] "Weird but not yet exploitable" behaviours recorded (future chain gadgets)
- [ ] Failed attempts logged (do not re-test with the same techniques)
- [ ] Findings recorded with reproduction steps, or killed with the gate question that killed them
