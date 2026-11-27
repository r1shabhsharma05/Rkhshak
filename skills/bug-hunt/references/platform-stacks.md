# Platform Stacks — stack-specific surface (test only when the stack matches)

Stack-specific skills exist because frameworks ship their own bug classes. Fingerprint the stack first (headers, error pages, JavaScript, file extensions) — never run a stack checklist against a stack that is not there.

## ASP.NET / SharePoint

ViewState deserialization (signed-only vs encrypted — signed-only with a known key is forgeable), machine-key recovery, request-validator bypass, `trace.axd` / `elmah.axd` disclosure, `customErrors` off (stack-trace leaks), classic Webforms / WCF / `.asmx` surface, SharePoint legacy SOAP login endpoints and farm version disclosure. A stack trace that reveals an exact framework version is context; the deserialization or the reachable debug endpoint is the finding.

## Laravel

Debug mode on (`APP_DEBUG=true` exposes full stack traces and environment values), Telescope / Horizon dashboards reachable without authorization, Ignition-style debug RCE on old versions, signed-URL manipulation. Debug mode on a staging host the owner controls is a finding when the trace exposes secrets or internal paths — verify what the trace actually contains.

## Next.js

Server Actions invoked directly with arbitrary arguments, middleware auth bypass via static-asset paths, ISR cache poisoning, image-optimization SSRF (`/_next/image` fetching internal URLs), RSC payload leakage (server-component data reaching the client). Test each against the app's own routes — a Server Action that runs without the UI's checks is the finding, not the existence of Server Actions.

## Node.js / Express

Prototype pollution → RCE chains (unsafe merge/assign), `trust proxy` misconfiguration (spoofed client IPs bypassing rate limits or IP allow-lists), `child_process` / `eval` injection, template-engine SSTI (EJS / Pug / Handlebars), path traversal. See `injection.md` for the underlying classes; this file is the reminder that Node stacks combine them (pollution → template → RCE).

## Spring Boot

Actuator endpoints exposed (`heapdump`, `env`, `loggers`, `mappings`, `shutdown`) — `env` returning secrets is the finding, `mappings` alone is mapping; SpEL injection → RCE; H2 console reachable; JMX exposure; Spring4Shell-class deserialization on old versions.

## LLM / AI features + RAG

- **Prompt injection:** direct ("ignore previous instructions") and indirect (instructions hidden in a document, page, or tool output the model reads). Prove by getting the model to perform an action it should not — exfiltrate data via a tool call, follow an injected instruction — not by getting it to say something rude.
- **Tool-use exfiltration:** model output rendered as markdown that triggers a fetch, or a tool result that leaks data into the model's reply to a different user.
- **ASCII smuggling / invisible instructions:** hidden characters in content that change model behaviour.
- **RAG / vector-store poisoning:** a poisoned document in the corpus that the retriever serves to other users across sessions — distinct from one-shot indirect injection because it persists. Prove by retrieving the poisoned content as a second user.
- **Agentic behaviour:** an agent with tools that follows injected instructions to take real actions (send, delete, transfer) — the action is the proof.
- AI output is never a finding by itself; the finding is the action or disclosure the injection causes.

## Enterprise platforms (opportunistic, owner-approved only)

SharePoint farms, identity platforms, and virtualization management planes have their own CVE chains and post-credential escalation paths. They belong in a red-team engagement with explicit scope, not in a first bug-bounty pass — flag the surface, confirm scope with the owner, and only then test.
