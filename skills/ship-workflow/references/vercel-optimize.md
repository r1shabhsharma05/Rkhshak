# Vercel Optimize — metric-backed cost and performance audit

Distilled in our own words from vercel-optimize (MIT). Full procedure, scripts, schemas, and citation library live in that source — this ref is the doctrine and the pipeline shape, not a copy of its scripts.

## Doctrine — the four rules that decide everything
1. **Observability first.** Recommendations start from production signals, not repo-wide grep. No metrics, no ranked route fixes.
2. **Deterministic gates.** A gate decides what deserves investigation; the agent does not pick candidates by feel.
3. **Candidate-bound scope.** Read only files named by a candidate or a route-local import chain. If a worker reaches for repo-wide grep, the candidate is malformed — drop it or abstain, never widen scope.
4. **Version-aware citations.** Cite only docs matching the detected framework version. A version-mismatched citation is stripped, not repaired by guessing.

## Prerequisites (stop if missing)
- Vercel CLI v53+ with `vercel metrics`, `vercel usage`, `vercel contract`, and `vercel api`; Node.js 20+.
- Authenticated CLI session; linked app directory (`vercel link`). `VERCEL_PROJECT_ID` helps resolve config but does not replace directory linkage for `vercel metrics`.
- Observability Plus for per-route metric-backed recommendations.
- Tokens via Secure Vault only; never put a token in a shell command, a `--token` flag, or an `Authorization` header typed in chat.

## Framework support — ask before proceeding when limited
| Framework | Status |
|---|---|
| Next.js App Router | Supported — strongest route mapping |
| Next.js Pages Router | Supported — scoped to Pages Router idioms |
| SvelteKit | Supported |
| Nuxt | Supported — fewer framework-specific recommendations |
| Astro | Limited — route mapping + generic checks only |
| Anything else (Hono, Remix, unknown) | Blocked by default — continue only if the owner accepts a limited platform/code-only audit |

If unsupported and the owner continues, say so explicitly and run the limited audit — never silently fall back to code-only mode.

## Pipeline
1. **Collect, scan, merge — into a fresh run directory per audit.** Never reuse briefs, outputs, or reports across runs. Collect Vercel signals (metrics, usage, contract on a shared 14-day window, same `--scope` everywhere — unscoped usage can report a personal org while route metrics come from a team project), scan the codebase, merge into one signals file. Do not read source files until the signals file exists and a gate points at a route, file, or setting.
2. **Stop on blockers.** Before gating, check: unsupported framework; unresolved project/scope (stop and ask for the exact project name/ID and team slug — never infer scope from `vercel whoami`); Observability Plus state (`payment_required` / probe failure → present the two-path choice: enable it and rerun, or accept a limited code-only run; `daily_quota_exceeded` → stop until the next UTC midnight reset or accept limited mode; `project_disabled` → enable it or accept limited mode; `not_linked` → link, then rerun; `forbidden` / `project_not_found` → fix auth/team scope); `no_traffic` → say route metrics are sparse and continue only if the owner accepts limited output.
3. **Gate candidates.** Default budget is 6 code-scope candidates with a diversity guardrail (expandable on the owner's word). The gate output lists what to launch, platform-scope recommendations, and what was gated out — gated-out items still appear in the report.
4. **Ask about scope when the gate says to.** Print the gate's message verbatim; ask the question it carries. Never summarise or rewrite it.
5. **Deep-dive and reconcile.** Investigate only launched candidates; reconciliation converts disproven candidates into observations (`metric_mismatch`, `error_storm`, `deployment_regression`, `scanner_only_no_metric`) before any source investigation.
6. **Briefs and investigation.** One brief per candidate (code-scope and platform both). 1–2 briefs: investigate inline. 3+: one worker per brief when the host supports it. Each worker reads only files listed in its brief plus route-local imports, and emits one JSON recommendation or one JSON no-change finding. No citations outside the provided subset; no framework features unavailable in the detected version.
7. **Verify recommendations mechanically.** Extract claims, verify files/citations/version fit, grade quality, withhold failures. A failed recommendation gets one regen attempt with its failures listed; keep it only if verification improves without gutting citations.
8. **Render the report and stop.** Print the rendered final message verbatim. Never add highlights, debug notes, raw counts, or extra explanation — render-time dedupe and safety drops can change the visible count, so never summarise from raw verification output.

## Recommendation rules — every recommendation must
- Trace to a launched candidate, a platform candidate, a pre-resolved observation, or a verified traffic-independent scanner finding.
- Include observed metric evidence and precise observed performance numbers.
- Cite verified files with line numbers when code is involved, plus at least one allowed citation matching the detected framework/version.
- Use cost magnitude phrases only — never a customer-facing dollar savings figure.
- Name a specific cache policy when recommending caching.
- Keep unsafe responses dynamic unless evidence proves them safe to cache: auth-sensitive paths, errors, fallback responses, missing content, invalid requests, geolocation/device-varying output, unversioned dynamic URLs.
- Never recommend "verify X is on" for facts already present in the signals (Fluid compute status, memory tier, regions, concurrency, timeout).
- Never frame wall-clock duration as a problem by itself for streaming, SSE, resumable chat, or intentionally long-lived routes — require evidence of avoidable pre-first-byte work, high active CPU, duplicate invocations, or post-response work that can move out of the user-visible path.
- Never recommend duration reductions for generated workflow orchestration routes (`/.well-known/workflow/v1/*`); workflow recommendations must name the boundary being changed (enqueue durable work and return a run ID, fix stream replay/closure/locks, reduce verified excess steps/storage).

## Scanner rules
- Scanner findings are supplementary. Drop findings annotated cold-path or no-route-mapping unless the scanner declares them traffic-independent.
- Traffic-independent examples: middleware matcher, source maps, React Compiler config, build settings. Route-local cache or data-fetch patterns need route-level traffic evidence.
- Known waste patterns: uncached dynamic routes that could be static, oversized images without optimisation, third-party scripts blocking load, middleware on every request, cold starts from heavy initialisation. Each finding names the file and the measurement, not just the pattern.

## Report language
Use: "recommendations ready", "observations from investigation", "investigated, no change recommended", "not investigated in this run". Avoid: "sub-agent", "abstention", "passRate", "quality score", "gate", "LLM".

## Failure copy (use as written, no sales copy)
- **No traffic in 14 days:** route metrics are sparse; only traffic-independent scanner findings and project settings can be checked until traffic accumulates.
- **Route-level metrics unavailable:** present the two-path choice (enable Observability Plus and rerun, or accept a limited code-only run) — never silently fall back.
- **Project not linked:** link the app directory, then rerun.
- **Most route-to-file mappings failed:** surface what matched; the rest appear under "Not investigated in this run".

## Honest limits
- Without Observability Plus there is no per-route metric-backed audit — only a limited code-only run, and only with the owner's explicit acceptance.
- With no traffic, routes cannot be ranked; the audit can only check settings and traffic-independent findings.
- Framework support is bounded (see table); route mapping degrades in monorepos with custom routing.
- Cost figures are magnitudes, never promised savings.

## Provenance
Distilled in our own words from vercel-optimize (MIT). Full procedure, scripts, metric registry, candidate docs, and citation library live in that source.
