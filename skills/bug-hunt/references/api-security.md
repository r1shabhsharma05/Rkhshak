# API Security — misconfig, GraphQL, gRPC, shadow APIs, CORS, CSRF, WebSocket

## API misconfiguration

- **Mass assignment / prototype pollution / HTTP verb tampering** — see `access-control.md` for mass assignment; verb tampering here: a GET that bypasses CSRF protection, `X-HTTP-Method-Override` that turns a safe method into a state-changing one, TRACE enabled.
- **Excess data exposure:** responses returning fields the UI never shows — each extra field is a candidate for the next test (IDs, internal flags, other users' data).
- **Spec exposure:** Swagger / OpenAPI / NSwag JSON left reachable — it is the API's own map. Use it for mapping; the exposure itself is context unless it reveals credentials or internal endpoints that then prove exploitable.
- **OData-style filter abuse:** filter/order/select operators that reach the database raw — boolean-logic blind extraction via filter operators, column disclosure via order/select, batched sub-operations that slip past per-request filters.

## GraphQL

IDOR via node lookups and global IDs; mutation IDOR (including mutations on AI/LLM features); cross-tenant queries; SSRF via URL arguments; batching denial-of-service (many queries in one request); query-cost bypass (deeply nested queries that evade cost limits); introspection left enabled on production (it is the schema — use it for mapping, report the bug it leads to). Prove each the same way as the REST equivalent: show another tenant's data, or a mutation that should not have succeeded.

## gRPC

Server reflection enabled (enumerates every service and method — the map); missing authentication or metadata-stripping on internal endpoints; plaintext gRPC; internal endpoint disclosure. Reflection on is context; an unauthenticated call to an internal method that returns or changes data is the finding.

## Shadow / zombie / undocumented APIs

Enumerate the full version history (v1/v2/beta/legacy, header- and subdomain-based versioning), pull and diff every schema. Old versions keep old auth — test the old version with the new version's assumptions. Endpoints found only in JavaScript are the highest-yield targets in modern apps: the SPA ships its entire backend map in the bundle.

## CORS

Origin reflection with credentials (`Access-Control-Allow-Origin` echoing the attacker's origin **plus** `Allow-Credentials: true` — that pair is the finding); null-origin trust; subdomain-regex bypass (unanchored, unescaped dot, prefix-only); pre-flight gating bypass. Reflection without credentials is usually low value — show what an attacker page can actually read. `postMessage` handlers without an origin check are the same class on the client side.

## CSRF

Modern variants: SameSite=Lax sibling-subdomain bypass, GraphQL mutations via GET, token validated only on some endpoints, token not bound to the session. Prove with a cross-origin request from a test page that performs the state change on a logged-in test account. A missing token on a GET that changes no state is not a finding.

## WebSocket

Cross-site WebSocket hijacking (missing Origin validation on the handshake), no per-message authentication (the handshake checks, the messages do not), message tampering, room/namespace authorization bypass. Prove by joining another user's room or performing another user's action over the socket.

## HTTP request smuggling

Front-end proxy and back-end disagreeing on where a request ends (Content-Length vs Transfer-Encoding, HTTP/2 variants). Prove with a smuggled request that the back-end actually executes — a differential in parsing alone is a hypothesis, not a finding. Multi-tool reproduction applies doubly here: reproduce with two independent stacks before claiming Critical.

## Host header injection

Password-reset poisoning (reset link built from an attacker Host → token theft → ATO), cache poisoning via an unkeyed Host header, routing-based SSRF (the Host picks the upstream, reaching internal services), path-override SSRF / ACL bypass. Prove the reset token arriving at the attacker address, or the poisoned cache served to a second user — not the reflected header alone.

## Cache poisoning

Unkeyed headers (`X-Forwarded-Host`, `X-HTTP-Method-Override`, Host) that change the cached response; reflected input stored in cache and served to everyone (reflected → stored XSS at CDN scale); method-override cache confusion. Proof requires a second, clean request receiving the poisoned response. A poisoned response only you can see is not poisoning.

## Open redirect

URL parameter, JavaScript redirect, meta refresh, header injection. Low impact alone — chain it: OAuth callback redirect → token theft → ATO, or phishing on the trusted domain. Report the chain.
