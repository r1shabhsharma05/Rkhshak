# Access Control — IDOR/BOLA, mass assignment, privilege escalation

## IDOR / BOLA (broken object-level authorization)

The highest-yield web class. Method: two test accounts, A and B. With A's token, request B's object by ID — order, document, profile, invoice, message thread. If the response contains B's data, it is proven. If it returns 200 with an empty body, an error, or A's own data, it is **not** proven — a 200 alone is never proof (see `payload-arsenal.md` body-diff rule).

- **Sequential IDs** are the first target; **UUIDs** need a leak source first (an API response, a shared link, a search index) — find the leak, then retry.
- **Write IDOR** beats read IDOR: changing B's email or password is direct ATO; changing B's order is integrity loss. Always test the write path after the read path.
- **Batch / list endpoints:** a list endpoint that returns all users' objects, or a filter parameter that can be removed, is the same bug at scale — show the scale (how many other users' records return).
- **Function-level:** a regular user calling an admin endpoint (`/admin/deleteUser`) is vertical escalation; test every admin path with a low-privilege token.
- **GraphQL / API variants:** node lookups by global ID, mutation IDOR, cross-tenant queries — see `api-security.md`.

## Mass assignment

Send extra fields on profile / account / reset endpoints — `is_admin`, `role`, `verified`, `balance`, `discount_rate` — and check whether the server blindly applies them. Detection signal: API responses that return fields the UI never shows (the server's model is leaking its shape). Prove by reading back the changed field as another role, or by using the granted privilege. Prototype pollution (`__proto__` in JSON merge paths) is the same family on Node stacks: a polluted prototype that reaches a sink is RCE in the server or XSS in the browser — prove the sink, not the merge.

## Privilege escalation (general)

- Horizontal: same role, another user's data or actions.
- Vertical: low role reaching a higher role's endpoint or data.
- Role confusion via parameter, cookie, header, or token claim tampering.
- "Admin can do X" is **not** a finding (centralization risk, killed by the gate). "Non-admin can do X that only admin should do" is.

## What "broken access control" is not

- A 403 that differs in body shape between roles (different backends, not a bypass).
- An endpoint that returns your own data when you pass someone else's ID (the server ignored the parameter).
- A debug/admin panel that is reachable but requires credentials you do not have and cannot bypass — note it, do not claim it.
