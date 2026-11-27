# Router + Pick Playbook — mode, mindset, class router, timing

## Mode confirmation (first line of the hunt notes, before anything else)

| Engagement type | What counts as a finding | What gets rejected |
|---|---|---|
| Bug bounty / private VDP | Impact-demonstrated bugs only — full chain to attacker-attainable harm | Hygiene alone (outdated software, permissive CSP, stack traces, info disclosure without concrete impact, "best practice" violations) |
| Red team | Hygiene + recon + defensive-state observations are all deliverables | Nothing — even "no finding here" is a reportable observation |
| Pentest (signed scope) | Depends on the scope document — read it explicitly | Out-of-scope assets, unsigned testing |
| Internal audit | Compliance-mapped findings | Findings without a control mapping |

If the mode cannot be answered from the user's instruction, ask once. Do not assume — the mistake costs both hunter and triager. Scope language is the tell: "in-scope / out-of-scope / safe harbor" means bounty discipline; "kill chain / objectives / flag capture" means red team; "compliance / executive report / remediation timeline" means audit-style. Mixed language: default to bounty discipline (most validation-strict) until the owner confirms otherwise.

## Mindset

Hunting is not "find a bug" — it is "prove an attack scenario". Think like an attacker with a specific goal, not a scanner looking for patterns.

**Daily discipline — define, select, execute.** Before touching any tool: define "today I target [feature/domain] to achieve [goal]"; select 1–2 vulnerability classes; execute only those. No wandering.

**Five goals (pick one per session):** confidentiality (steal data), integrity (modify data), availability (disrupt service, app-level only), account takeover, remote code execution.

**Four thinking domains:**
- *Critical thinking — question trust boundaries.* A disabled frontend control means nothing; send the request directly. A `user_role=user` cookie, a `price=1000` field, a blocked `<script>` tag — each is a hypothesis to test, not a fact.
- *Developer psychology.* Feature A has auth checks, so similar feature B (newly added) probably does not. Complex flows (coupon + points + refund) hide edge-case bugs. A `/api/v2/` endpoint implies a `/api/v1/` with weaker auth.
- *Multi-perspective.* Horizontal (same role, another user's ID), vertical (regular user → admin endpoint), data flow (hidden params in JSON: `debug`, `discount_rate`), time/state (races, post-delete sessions), client environment (mobile user-agent → legacy API), business impact ("what is the money damage if this breaks?").
- *Tactical pattern detection.* Naming anomalies (`userId` everywhere, suddenly `user_id` — different developer, weaker security), error differences (same 403, different JSON shape — different backends), environment differences (staging has debug headers, CSP off), version differences (JS before/after an update — new endpoints, removed params), third-party integrations (webhook signature missing?).

**Amateur vs pro:** recon is the whole asset map, not the main domain; discovery looks for design contradictions, not errors; exploit builds bypasses instead of giving up; escalation chains to real harm instead of reporting the phenomenon; reporting quantifies business risk; retest analyses the fix method for incomplete patches.

**Two routes:** feature-based ("this feature is complex — deep-dive its inputs") or vuln-based ("I want IDOR — find endpoints with sequential IDs").

**Anti-patterns:** program hopping (stick with one target a minimum of 2 weeks / 30 hours); tool-only hunting (automation finds duplicates, manual testing finds unique bugs); rabbit holes (45-minute cap per parameter); no goal ("just looking around" is wasted time).

## The 5-phase non-linear workflow

Recon → Map → Find → Prove → Report, with free movement backwards. Stuck at any phase, return to a previous one. A new API found in phase 3 means return to phase 2 and map it. A WAF block in phase 4 means return to phase 1 for the origin IP. If a Critical appears in the first 30 minutes of recon, stop reconning, validate it fully, report it, then return.

**Wide or deep?** New program, first day, wildcard scope, or a scope update — wide (recon sweep). Main webapp, here more than 3 days, or an interesting subdomain found — deep (focused testing).

**Time allocation shifts by engagement:** SaaS bounty ≈ 10% recon / 70% hunt / 20% validate+report; external red team ≈ 40 / 30 / 30; scoped pentest ≈ 0 / 60 / 40; enterprise single-product ≈ 5 / 50 / 45. Spending half a SaaS bounty in recon is procrastination; spending a tenth of a red-team engagement there means the attack-surface map — the deliverable — was never built.

## Class router — what input → what to test

| What you are testing | Load |
|---|---|
| ID parameter (`user_id`, `order_id`) | `access-control.md` (IDOR) |
| Search / filter / sort field | `injection.md` (SQLi, NoSQLi) |
| URL input, webhook, PDF generation | `injection.md` (SSRF) + `api-security.md` |
| Text field reflected in a page | `injection.md` (XSS, DOM) |
| File upload | `injection.md` (upload, XXE in documents) |
| Price / quantity / coupon | `business-logic.md` |
| Login / 2FA / password reset | `auth-session.md` |
| Profile-update API | `access-control.md` (mass assignment) |
| Template / wiki editor | `injection.md` (SSTI) |
| API with version history | `api-security.md` (shadow APIs) |
| Cloud console, buckets, CI | `cloud-misconfig.md` |
| Smart contract / token (owner asked) | `web3-opportunistic.md` |
| Nothing obvious | `recon-pipeline.md` — fuzz, then error-based probing |

## Timing rules (enforceable)

- **5-minute host rule:** nothing interesting on a host after 5 minutes — skip it, try the next host.
- **20-minute rotation clock:** every 20 minutes ask "am I making progress?" No — rotate endpoint → subdomain → vuln class → target.
- **45-minute rabbit-hole cap:** stuck on one parameter for 45 minutes — stop, move on, sleep on it.
- **20-minute endpoint rule:** nothing after 20 minutes on one endpoint — rotate.
- **2-week / 30-hour rule:** one target minimum before switching programs.
- **A→B signal:** one bug found — the same developer made more mistakes nearby. Hunt siblings for 20 minutes before moving on.
- **4-hour dead candidate:** a candidate that will not reproduce on a second account after 4 hours is dead. Document the retraction, move on.

## Pushback protocol (when the owner says "find more")

Default assumption: the owner is correct, the hunt stopped early. Before pushing back: re-read 3 more class references beyond what was loaded, chosen to match the observed surface; re-attack the same surface with those checklists, walking every step even if it feels redundant; document negatives as coverage. Only after exhausting those checklists, push back — with a concrete list of what was tested, not a feeling.
