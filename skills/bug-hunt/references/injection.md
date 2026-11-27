# Injection — SQLi, NoSQLi, XSS, SSTI, XXE, LDAP, LFI, deserialization, RCE

## Probing order (applies to every class below)

1. **Error-based first:** send a quote, a double-quote, a template probe (`{{7*7}}`, `${7*7}`) — watch for 500s and stack traces.
2. **No error? Time-based:** sleep/delay payloads — watch response time (see `payload-arsenal.md` statistical-sample rule: one slow response is jitter, not signal).
3. **No time difference? Out-of-band:** a callback to a listener you control — watch for the DNS/HTTP callback, sub-tagged per sink so you know which sink fired.
4. **Still nothing? Boolean:** true-condition vs false-condition — watch content-length differences.

## SQL injection

Test every ID-like, search, filter, and sort parameter. Modern variants: ORM raw fragments, `$where`-style operators smuggled through ORMs, second-order injection (payload stored, executed later in another query). Error-based extraction first; blind via boolean/time extraction; file-write or out-file only where it proves code execution, never on production data. A database error message alone is not a finding — show data exfiltrated from a real table.

## NoSQL injection

MongoDB operator injection (`$where`, `$regex`, `$gt`, `$ne`) in JSON bodies — an auth bypass via `{"username": {"$ne": null}, "password": {"$ne": null}}` shape is the classic test. CouchDB and Redis command injection where the stack uses them. Same proof bar as SQLi: show data, not an error string.

## Cross-site scripting (XSS)

- **Reflected:** input echoed in the response without encoding. Test with a unique marker first (see `payload-arsenal.md` — marker discipline), then a real execution proof. `alert(1)` proves reflection; cookie/token theft or a forced action proves impact.
- **Stored:** payload persists and executes for other users — highest impact, especially on pages privileged users view.
- **DOM:** the sink is in JavaScript (`innerHTML`, `document.write`, `eval`, location hash flows). Trace sink back to source; test with a fragment payload.
- **Bypasses:** event handlers when `<script>` is blocked, SVG/HTML file uploads that execute on the trusted origin, markdown/wiki renderers viewed by privileged users, `postMessage` handlers without an origin check.
- **Self-XSS alone is not a finding** — chain it (a CSRF that triggers it, a cache-poison that stores it) or kill it. See `chains-escalation.md`.

## Server-side template injection (SSTI)

Jinja2, Twig, Freemarker, ERB, Thymeleaf, Smarty and friends. Detection probe is math in template syntax (`{{7*7}}` → `49` means the template engine evaluated it). From evaluation to RCE is engine-specific — prove the step you claim, do not assert it.

## XML external entities (XXE)

File upload (SVG, office documents), SOAP endpoints, SAML assertions, and any endpoint that accepts XML. Classic in-band file read; blind out-of-band via parameter-entity callbacks (two-stage exfiltration). **OOB-or-it-didn't-happen gate for blind cases:** a blind XXE claim without a callback is unproven. Content-type swap (JSON → XML) sometimes reaches a parser the JSON path never touches. XXE can chain to SSRF (cloud metadata) and to local file read — follow the chain.

## LDAP / XPath injection

Special-character set (`* ( ) \ NUL /`) in login and search fields. Auth bypass via wildcard filters; blind character-by-character attribute exfiltration; directory enumeration. Same proof bar: show an attribute value, not a changed error message.

## HTML injection

Input rendered as raw HTML without script execution. Lower severity than XSS, but enables phishing inside the trusted page, defacement, and — chained with a form or a login prompt — credential theft. Report the chain, not the tag.

## Local / remote file inclusion and path traversal

`../` traversal, wrapper abuse (`php://filter`, `zip://`, `phar://`), log poisoning to RCE, filter-chain RCE without any upload. Prove with a file outside the web root that only the server could read (a fictional marker file on a staging host, never a real secret). RFI only counts where the server actually fetches and executes the remote file.

## Insecure deserialization

Java gadget chains, PHP object injection, Python pickle, .NET formatters, Ruby marshal. Deserialization-to-RCE is almost always Critical — but only when the gadget chain is demonstrated, not when a serialized blob merely exists. Log4Shell-style JNDI lookup is the same class: a lookup string that reaches a server you control.

## Remote code execution (general)

Every path above can end in RCE; RCE as a class means proving command execution on the server — a command whose output (or side effect, via OOB) you observe. Never run destructive commands, never touch production data, never exfiltrate real data. On staging, a harmless marker command (`id` output to a log you can read, or a callback) is the proof; anything more needs the owner's explicit word.

## Source / build-artifact leakage (recon for this file)

JavaScript source maps, exposed `.env` / `.git`, Swagger/OpenAPI JSON, webpack chunks with hardcoded values. A leaked secret counts only if verified working; a leaked source map counts as the route to the next bug, and the next bug is the finding.
