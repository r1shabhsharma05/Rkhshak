# Seven-Question Gate — run before writing any report

Ask **in order**. One wrong answer = **STOP immediately** and kill the finding. A killed finding is not a failure — it is the gate working. These gates kill **individual findings**; they never authorize stopping the engagement. Coverage discipline and finding-correctness discipline are separate axes — both stay on full.

## Q1: Can an attacker use this RIGHT NOW, step by step?

Complete this template:

```
1. Setup:   I need [own account / another user's ID / no account]
2. Request: [exact HTTP method, URL, headers, body — copy-paste ready]
3. Result:  I can [read / modify / delete] [exact data shown in response]
4. Impact:  The real-world consequence is [account takeover / PII read / money stolen]
5. Cost:    Time: [X minutes], Capital: [$0 / $X subscription required]
```

**If you cannot write step 2 as a real HTTP request → KILL IT.**

## Q2: Is the impact on the program's accepted impact list?

Check the program page ("Vulnerability Types" / "Out of Scope"). Common tiers: Critical — any-user ATO without interaction, RCE, SQLi with data exfil, admin auth bypass; High — mass PII exfil, privilege escalation, internal SSRF with data, stored XSS affecting all users; Medium — IDOR on specific non-critical data, XSS on a sensitive page requiring a click; Low — non-sensitive info disclosure, clickjacking with proof. **If your bug maps to a listed exclusion → KILL IT.**

## Q3: Is the root cause in an in-scope asset?

Confirm: the vulnerable domain is on the in-scope list; it is a production asset (not staging/dev unless explicitly in scope); it is not a third-party service the company merely uses. **If out of scope → KILL IT.**

## Q4: Does it require privileged access that an attacker cannot realistically get?

"Admin can do X" = centralization risk = **KILL IT** (on almost every program). "Non-admin can do X that only admin should do" = valid. "Requires physical access / MFA device" = usually invalid. "Requires a compromised victim account" = questionable, low severity at best.

## Q5: Is this already known or accepted behaviour?

Search the program's disclosed reports (endpoint name + bug class), the target's issue tracker, the changelog, and the API/design docs. **If acknowledged or a documented design decision → KILL IT.**

## Q6: Can you prove impact beyond "technically possible"?

- XSS → show actual cookie theft or session hijack, not just an alert box.
- SSRF → hit an internal endpoint that returns data, not just a DNS ping.
- SQLi → show actual data exfil from a real table, not just an error message.
- IDOR → show actual other-user data in the response, not just a 200 status code.

**If you can only show "technically possible" → DOWNGRADE severity, do not kill.** And run the Pre-Severity Gate: re-ask all 7 questions against the **Critical claim specifically**, not the generic "is this a bug" claim. Critical means impact-demonstrated, not impact-inferable — a primitive that *should* let you do X, without X demonstrated end to end on a test account, is not Critical.

## Q7: Is this a known-invalid bug class?

Check the never-submit list in `reporting-templates.md`. If it is on the list without a chain → **KILL IT.**

## Pre-submission gates (after the 7 questions)

1. **Reproducibility:** the exact steps reproduce on a second account / second session.
2. **Multi-tool (Critical/High):** reproduced via two independent tools — see `payload-arsenal.md`.
3. **Scope re-check:** the asset, endpoint, and impact are all still in scope at submission time (scope changes mid-hunt).
4. **Evidence hygiene:** screenshots/recordings redacted — no real credentials, no real personal data, no session tokens in the evidence. Redact before attaching, not after.

## Retraction discipline

If a finding collapses under re-testing (a timing signal that was jitter, a bypass that was a byte-identical body, a "bypass" that was the layer-ordering trap), retract it in the hunt notes with the reason and the rule that caught it. A retracted finding that is documented is worth more than a submitted finding that comes back N/A: it protects the hunter's validity ratio and stops the next session repeating the same mistake.
