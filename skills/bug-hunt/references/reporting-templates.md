# Reporting Templates — write the report only after the gate passes

## The most important rule

Impact first. Sentence one is what an attacker **can do**, not what the code looks like. A triager decides in the first paragraph whether to keep reading — lead with the harm, then the proof.

## Title formula

`[Bug Class] in [Endpoint/Feature] allows [role] to [impact]`

Example (fictional target): `[IDOR] User order history accessible without authorization via /api/users/{id}/orders`.

## Report template (keep under 600 words)

```
## Summary
One paragraph. Impact first: what an attacker can do, to whom, at what scale.

## Vulnerability Details
What the flaw is, where it lives, why it exists (root cause in one or two sentences).

## Steps to Reproduce
Numbered, exact, copy-paste ready. Two test accounts where the bug needs them.
Include the exact HTTP requests (method, URL, headers, body) and the exact
response that proves impact (other user's data, changed state, stolen token).

## Impact
Who is affected, how many, what the money / data / access consequence is.
Prerequisites minimized honestly (clicks, accounts, preconditions).

## Recommended Fix
Root-cause fix (server-side check, not a UI hide). One paragraph.

## Supporting Materials
Redacted screenshots / recordings / request logs. No real credentials, no real
personal data, no live session tokens anywhere in the evidence.
```

Platform templates differ in section names (one platform wants "Description", another "Proof of Concept", another "Severity Justification") — the content is the same: impact, exact reproduction, proof, fix. Adapt the headings, never the evidence bar.

## CVSS 3.1 quick scoring (score must match actual impact)

- Score what you **demonstrated**, not what you imagine. A stored XSS you proved steals sessions scores higher than one you only reflected.
- Attack Vector: Network vs Adjacent vs Local vs Physical — as demonstrated.
- User Interaction: None vs Required — count the clicks honestly.
- Privileges Required: None vs Low vs High — as demonstrated.
- Impact (Confidentiality / Integrity / Availability): None / Low / High — per the data or action actually reached.
- If the score and the program's severity tier disagree, the program's tier wins the report wording — note the CVSS, do not argue it.

## Severity decision guide

- **Critical (P1):** any-user ATO without interaction, RCE, SQLi with data exfil, admin auth bypass — all impact-demonstrated, not inferred.
- **High (P2):** mass PII exfil, privilege escalation, internal SSRF with data, stored XSS affecting all users.
- **Medium (P3):** IDOR on specific non-critical data, XSS on a sensitive page requiring a click.
- **Low (P4):** non-sensitive info disclosure, clickjacking with proof.

**Downgrade counters:** requires a compromised victim account; requires heavy user interaction; affects one user only with no scale path; precondition the attacker cannot realistically arrange. Each counter moves the severity down one step unless the impact demonstrably outweighs it.

## Never-submit list (without a chain, these are killed by Q7)

Outdated software alone; permissive CSP alone; stack traces alone; info disclosure without concrete impact; "best practice" violations; self-XSS alone; clickjacking without a demonstrated forced action; missing rate-limit header alone; missing security header alone; a DNS ping alone for SSRF; an error message alone for SQLi; a 200 status alone for IDOR; `alert(1)` alone for XSS impact. Each becomes reportable only when chained to demonstrated harm — see `chains-escalation.md`.

## Conditionally valid (only with a chain)

| Primitive | Valid when chained to |
|---|---|
| Self-XSS | CSRF trigger, cache poison, or stored delivery |
| Open redirect | OAuth token theft, or phishing with a demonstrated victim action |
| Low-impact info disclosure | A second primitive that uses the disclosed data (UUID leak → IDOR) |
| Missing rate limit | A demonstrated enumeration or brute-force path with realistic cost |

## 60-second pre-submit checklist

- [ ] All 7 gate questions pass, in order, written down.
- [ ] Title follows the formula.
- [ ] Steps to reproduce are copy-paste ready and reproduce on a second account.
- [ ] Impact sentence is first; report under 600 words.
- [ ] CVSS matches demonstrated impact.
- [ ] Evidence redacted (no real credentials, personal data, or live tokens).
- [ ] Scope re-checked at submission time.
