# Chains + Escalation — turn a primitive into real harm

A primitive is what you found. A chain is what it lets an attacker do. Bounty programs pay for the chain.

## Escalation decision trees

**XSS found →** Can it steal a cookie/token (session hijack → ATO)? Cookie HttpOnly → force an email change via scripted request (→ ATO)? Self-XSS only → find a CSRF to trigger it, or a cache poison to store it.

**IDOR found →** Can it read PII (automate, show scale)? Can it change password/email (direct ATO)? UUID only → find the UUID leak source, then retry.

**SSRF found →** DNS only → **do not report**; try the cloud metadata address. Metadata reachable → extract keys → RCE. Internal port scan → find an internal service → RCE.

**SQLi found →** Error-based → extract data (passwords, tokens). File-write available → web shell → RCE. Blind → boolean/time extraction.

**Open redirect found →** OAuth flow → token theft → ATO. `javascript:` scheme → XSS.

**Low impact, cannot escalate alone →** find a connector gadget — a second primitive that turns it into harm. A low primitive with no connector is context, not a finding.

## Chain templates (senior hunting)

- Reflected XSS + cache poisoning → persistent stored XSS at CDN scale.
- Self-XSS + CSRF trigger → effective stored XSS → ATO.
- DOM XSS on a sign-in or OAuth callback → fragment token capture → ATO.
- SVG-upload XSS + CSP bypass → script execution on the trusted origin → token theft.
- `postMessage` XSS + origin-check bypass → cross-origin token exfiltration → ATO.
- Markdown/wiki XSS + privileged viewer → cross-privilege stored XSS.
- Host-header injection + password reset → token theft → ATO.
- Open redirect + OAuth → token theft → ATO.
- SSRF + cloud metadata → credential extraction → RCE.

## Escalation checks (after proving impact)

- [ ] Can the attack work with 0–1 clicks? (Minimize prerequisites — each required click or precondition lowers severity.)
- [ ] Does it affect all users or a specific role?
- [ ] What is the business money impact?
- [ ] Does it need a victim account, a privileged account, or no account? ("Requires a compromised victim account" is questionable, low severity at best.)

## A→B signal

One bug found means the same developer made more mistakes nearby. Before moving to a new surface, spend 20 minutes hunting siblings: same endpoint family, same developer's other features, same pattern in another parameter. Record negatives — a confirmed "no bug here" is coverage.

## Retest after a fix

When a fix lands, re-test for a bypass: analyse the fix method, not just whether the old proof fails. An incomplete patch (blocked payload X, payload Y still works; check added on one endpoint, sibling endpoint unpatched) is a new bug — report it as one, with the same gate.
