# Auth + Session — bypass, takeover, reset, MFA, tokens, SSO

## The layer-ordering trap (read before claiming any auth bypass)

A validation error does **not** prove you passed authentication. Many stacks put a global input sanitiser, body parser, or schema filter **in front of** the auth middleware — a malformed body is rejected before auth is ever consulted, and the response is indistinguishable from "auth passed, validation failed".

**The test:** re-send with a minimal **well-formed** body. If the malformed body gave a 400 and the well-formed body gives a 401, auth is present and working — there is no bypass. Only a well-formed request that reaches business logic without credentials is a bypass. This is the highest-confidence false positive in the whole auth class.

## Auth bypass

- Direct navigation past login / MFA steps to post-login URLs.
- Missing auth on an endpoint the UI never links to (found via JavaScript or API mapping).
- Parameter tampering: role fields in cookies or bodies (`user_role=user` → `admin`), hidden `is_admin` flags.
- Legacy endpoints: old API versions, old SOAP/XML login endpoints, debug or internal login paths left reachable.
- Parser differentials: two parsers disagreeing on the same request (duplicate parameters, encoding tricks) so one sees "authenticated" and the other sees the attacker input.

## Account takeover — 9 paths (check each, in order)

1. Password-reset flaws: host-header injection redirecting the token, predictable/numeric tokens, token leaked in Referer or API response, no expiry, token reuse.
2. Email change without re-authentication or without verifying the new address.
3. OAuth flaws: missing `state`, open redirect in the callback, token confusion between providers.
4. Session flaws: fixation, no invalidation on password/email change, predictable session IDs.
5. JWT forgery (see below).
6. SAML signature stripping / wrapping (see below).
7. MFA bypass (see below).
8. Brute force / enumeration (see below).
9. Chained primitives: stored XSS on a login page, CSRF that changes email, cache poisoning that serves a poisoned login page.

## Forgot password / account recovery

Five patterns: (1) username enumeration via different responses for valid vs invalid email — confirm with the statistical-sample rule, one response-time difference is jitter; (2) reset token exposed directly in the API response body; (3) token predictable or short; (4) token never expires or survives use; (5) reset link built from an attacker-controlled Host header. A reset token that reaches an attacker-controlled address is ATO — prove the token arrives, then stop (do not use it against a real account).

## MFA / 2FA bypass

Seven patterns: (1) MFA not enforced on sensitive endpoints (password change, email change accepted without a challenge); (2) MFA step skipped by direct navigation; (3) MFA-to-... handoff tokens reusable or predictable; (4) backup codes with no rate limit; (5) MFA reset flow weaker than the MFA itself; (6) "remember this device" token that never expires or is not bound to the device; (7) step-up auth missing on privilege escalation. Prove by completing the sensitive action on a test account without the second factor — not by reaching the page.

## Session management

Fixation (no regeneration on login), insufficient invalidation on logout / password change / email change, predictable or low-entropy session IDs, JWT used as a session with no revocation. Test with two test accounts: log in as A, change A's password, check whether A's old session still works. A session that survives a password change is a live finding.

## JWT — cryptographic failures

`alg:none` signature stripping; RS256→HS256 key confusion (server's public key used as the HMAC secret); weak secrets (brute-forced offline, never online against production); `kid` / `jku` header injection pointing the server at an attacker key. Non-crypto JWT handling (mass assignment of claims, missing expiry checks) belongs to `access-control.md`. Prove by forging a token for a test admin identity and using it — a decoded token alone proves nothing.

## OAuth

Missing or non-validated `state` (CSRF on the login flow), open redirect in `redirect_uri` (token theft), authorization-code leakage via Referer, PKCE missing on public clients, token confusion (an access token from one provider accepted as another's). Chain open redirect → OAuth token theft → ATO is the high-value path.

## SAML / SSO

XML Signature Wrapping (modify the assertion while the signature stays valid by relocating the signed element), signature stripping, comment injection in identifiers, parser differentials between the identity provider and the service provider. Prove with a test identity provider account, never a real one.

## Brute force / rate limiting

Login brute force, OTP/2FA brute force (a 6-digit code is a 10^6 keyspace — no rate limit means it falls), password-reset-token brute force, credential stuffing, username/email enumeration via error strings, status codes, or timing (timing claims need n ≥ 10 interleaved trials — see `payload-arsenal.md`). A missing rate limit is only a finding with a demonstrated enumeration or brute-force path and a realistic cost; "no rate limit header observed" alone is hygiene.

## CAPTCHA bypass

Six patterns: (1) CAPTCHA field omitted from the request and the server never checks; (2) a solved token replayed (no single-use enforcement); (3) token validated only client-side; (4) the challenge endpoint returns the answer; (5) an alternate endpoint performs the same action without CAPTCHA; (6) token bound to nothing (any solved token works for any action). Prove by completing the protected action with no valid CAPTCHA, on a test account.
