# Payload Arsenal — probing discipline + false-positive prevention

Most retracted findings come from four recurring process bugs. Each rule below is a hard rule, not a tip.

## Marker discipline

When testing for reflection, cache poisoning, parameter pollution, or out-of-band callbacks, the marker string you inject **must be unique and unmistakable**.

- Markers are random alphanumeric strings, **8+ characters**, no English words, no protocol keywords.
- **Never** use `test`, `marker`, `evil`, `attacker`, `payload`, `javascript`, `script`, `AAAA`, `BBBB`, your own domain, or any string that could plausibly appear naturally in the target's HTML, JavaScript, or error messages.
- Good markers: a random string like `x4hd2k9pq`, or a callback subdomain prefix unique to the test.
- Before claiming reflection: search the **baseline** (no-marker) response for the marker string. If it appears naturally, change your marker. This single check catches most false-positive reflection reports.
- For out-of-band testing, sub-tag each callback payload so the callback identifies the specific sink that fired.

## Body-diff rule

A bypass claim requires a response **body** differential, not just a status code.

- 200 OK with a byte-identical body to the baseline is **not** a bypass.
- 200 OK with a few bytes' difference might be — verify what changed (correlation ID? timestamp? real content?).
- Always diff the body side by side before claiming a bypass.
- Status-code-only claims ("this header gave 200 instead of 403") are the most commonly rejected category on bounty platforms.

## Statistical-sample rule (timing-based claims)

Single outliers are **not** signal. Network jitter routinely produces 2× outliers.

- Minimum sample: **n ≥ 10 interleaved trials per group** (control + test, randomised order, not back-to-back).
- Compute mean, median, and standard deviation for each group.
- A signal requires the suspect group's mean to be **≥ 2σ above** the control group's mean.
- A single 2× outlier in n=1 testing is jitter, not signal. Retract it.

## Iteration discipline (>5 iterations)

Any test that iterates more than 5 times belongs in a script with per-iteration error handling and logging — not in a shell loop, where a failed expansion can silently run zero iterations and produce output that looks complete. Always count results: if you expected 100 probes and got fewer than 50 lines of output, the loop ate something.

## Multi-tool reproduction bar (Critical / High only)

Before labelling a finding Critical or High, reproduce it via **at least two independent tools** (different stacks, different HTTP libraries). Cross-tool consistency rules out tool-artefact findings — a timing differential that appears in one client and disappears in another was an artefact, not a bug. The reproduction steps in the report must be paste-ready: a triager copies them verbatim. If one reproduction path needs special flags, include an alternative.

## Out-of-band gate

For blind injection (SSRF, XXE, SSTI, RCE): a claim without an observed callback — DNS or HTTP, sub-tagged to the sink — is unproven. A DNS ping alone proves reachability, not impact; follow it to data (an internal endpoint that returns data, a file that is read, a command whose side effect you observe).

## What is never proof

- A scanner line alone.
- A status code alone.
- A single timing outlier.
- An error message alone (unless it leaks data that enables the next step — then the next step is the finding).
- `alert(1)` for XSS impact (proves reflection; impact needs theft or a forced action).
- A DNS ping for SSRF impact (proves reachability; impact needs an internal response with data).
