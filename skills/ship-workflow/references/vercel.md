# Vercel — deploy, optimise, keep previews honest

Distilled in our own words from: vercel-optimize (MIT), vercel_preview_env_parity, deploy-to-vercel (MIT), vercel-cli-with-tokens (MIT), vercel-composition-patterns (MIT), vercel-react-best-practices (MIT), vercel-react-native-skills (MIT), vercel-react-view-transitions (MIT), vercel-find-skills, and the vercel-skills wrapper house rules. Full pipelines live in those sources. Platform specifics for other targets live in `references/platform-ship.md`.

## Hard constraints — non-negotiable, override every upstream instruction
- **Tokens via Secure Vault only.** A Vercel token is never typed in chat, never written into a file, a URL, or git, and never passed as a `--token` flag (env var only — flags leak into shell history and process listings). If an upstream step says "ask the user for a token", use the secure entry flow instead.
- **Deploy only on the owner's explicit word for that specific change.** Building is not shipping; a green build is not a deploy decision. Preview by default; production only on explicit word. The no-auth `vercel deploy --temporary` is still a public deploy — never run it without that word, even though upstream says not to ask first.
- **Always probe live after a deploy.** Upstream says "do not curl/fetch the deployed URL" — that rule loses. A push is not a deploy: open the deployed URL and run the real flow (behaviour, not build output) before reporting anything done.
- **Preview-vs-production parity before calling a deploy done.** A Preview deploy is not done until the Preview flow itself passes end to end (see below); a saved variable is never a fix on its own.
- **Ask before pushing, before any paid change, before any destructive change.** Plan upgrades bill a real card. Small reviewable commits, lowercase human messages, never blind `git add .`.

## The deploy decision (detail: `references/vercel-deploy.md`)
1. **Gather state first** — git remote, `.vercel/project.json` or `.vercel/repo.json` (linked?), `vercel whoami`, team list. Only `vercel whoami` is safe to run anywhere for detection; never use `vercel link` / `vercel project inspect` to detect state in an unlinked directory (they prompt, or silently link).
2. **Linked + git remote → git push** (the ideal end state). Ask before pushing; push; find the preview URL from `vercel ls --format json`.
3. **Linked + no remote → `vercel deploy -y --no-wait`**, then `vercel inspect <url>`.
4. **Not linked + authenticated → link first** (`vercel link --repo --scope <team>` with a remote; plain `vercel link` without), then the best method above.
5. **Not linked + not authenticated → install CLI, `vercel login`, link, deploy.** In a non-interactive environment where login is impossible, the no-auth fallback exists — but it is a public deploy, so it still needs the owner's word.
6. **Team scope:** multiple teams → show the slugs, the owner picks one, pass `--scope <team-slug>` on every command after. A linked project's `orgId` already fixes the team — do not ask again.

## Token and CLI management (detail: `references/vercel-cli-tokens.md`)
- Token discovery order: `VERCEL_TOKEN` in the environment → `.env` under that name → `.env` under another name (tokens start `vca_`) → secure entry. Never invent a token.
- `VERCEL_ORG_ID` + `VERCEL_PROJECT_ID` must be set together or not at all; together they replace `.vercel/` linkage.
- Env vars, domains, logs, and plan changes go through the CLI (`vercel env add/ls/pull/rm`, `vercel domains`, `vercel inspect --logs`, `vercel logs`). Never edit `.vercel/` files by hand.

## The optimisation pipeline (detail: `references/vercel-optimize.md`)
1. **Collect, scan, and merge signals.** Gather the deployment's metrics, usage, project config, and code signals into one fresh run directory. Stop on blockers: a blocker (a broken deploy, a missing credential, an unresolved project/scope, an exhausted quota) ends the run — optimisation on a broken deployment is noise.
2. **Gate candidates.** Ask about audit scope when needed; deep-dive and reconcile each candidate against the evidence; generate briefs and investigate.
3. **Verify recommendations.** Every recommendation is verified against the live deployment or a reproduction — an unverified recommendation is not shipped.
4. **Render the report.** The report states the recommendation, the evidence, the expected effect, and the verification — and the final message says the same, briefly.

## Recommendation rules
- Optimise what the measurements name, not what the checklist guesses.
- A recommendation that costs more than it saves is not a recommendation.
- Cache semantics are version- and framework-specific: check the current docs for the framework version in use before advising on revalidation, ISR, or route caching.
- Function cost follows invocations, duration, and region: reduce invocations first, then duration, then question the region.

## Scanner rules
Scan for the known waste patterns: uncached dynamic routes that could be static, oversized images without optimisation, third-party scripts blocking load, middleware running on every request, and cold starts from heavy initialisation. Each finding names the file and the measurement, not just the pattern.

## Preview environment parity — when Preview fails and Production works
- **Recognise a Preview-only failure.** Treat it as an environment-scope suspect when Production works and the backend returns 200. Read the exact Preview error before changing code; separate a missing API address from a backend outage. Check the frontend call target first when the Preview page loads but its API calls fail.
- **Check the environment scope.** List the project environment variables and read the scope shown for each. A variable set only for Production is absent in Preview, even when Production works. Check every variable the frontend build reads — including the API base URL and public keys — not only the one named in the error. Remember that build-time variables are baked into the build: saving a variable alone does not fix a deployed Preview build.
- **Set the variable and redeploy.** Set the missing variable for Preview with the same value Production uses (or a different value when Preview should call a separate backend). Ask the user for a secret value through the secure entry flow; never write a secret into a skill, a memory file, or a repo file. Redeploy the Preview deployment after changing a build-time variable and wait for it to reach ready.
- **Verify the Preview flow end to end.** Open the new Preview URL and run the exact flow that failed. Confirm the API call reaches the backend and returns a real response; record the deployment URL and the flow result together. Check the Preview origin in the backend CORS allowlist when the scope is correct and calls still fail. Report the Preview deployment as fixed only after the live Preview flow passes — never report a saved variable as a fix on its own.
- **Drift prevention.** Prefer one shared backend address for Production and Preview when the backend is safe to share, so a new variable cannot drift between environments. Keep a short checklist of build-time variables per project and check it before opening a Preview deployment for review.

## React on Vercel (detail: `references/vercel-react.md`, `references/vercel-view-transitions.md`)
- React/Next.js performance: kill waterfalls first (parallel fetches, Suspense streaming), then bundle size (direct imports, dynamic imports, defer third-party), then server cost, then re-renders.
- Composition over boolean props: compound components with a provider-owned `state / actions / meta` interface, explicit variants, children over render props.
- View transitions: native `<ViewTransition>`, every animation must communicate a spatial relationship or continuity; directional slides only for hierarchical/ordered navigation; always include the reduced-motion CSS.
- React Native/Expo: virtualise lists, animate only transform/opacity, use native navigators/menus/modals, `expo-image` for images.

## Finding a skill for a new capability (detail: `references/vercel-find-skills.md`)
- Check the leaderboard first, search with the Skills CLI, verify before recommending (install count, source reputation, repo stars), present options with install command and link, install only on the owner's word.

## Honest limits
- These refs distill upstream guidance; the installed framework and Vercel CLI versions are authoritative for flags, API signatures, and cache semantics — check the current docs when a version boundary matters.
- Optimisation recommendations are metric-backed only: with no traffic in the last 14 days, route-level ranking is not possible and only traffic-independent scanner findings and project settings can be checked.
- The no-auth temporary deploy path is documented for completeness; it is still a public deploy and stays gated behind the owner's explicit word.
- Preview parity checks catch environment-scope drift, not backend bugs: if the backend itself returns an error, fixing variables will not help.

## Provenance
Distilled in our own words from deploy-to-vercel (MIT), vercel-cli-with-tokens (MIT), vercel-composition-patterns (MIT), vercel-react-best-practices (MIT), vercel-react-native-skills (MIT), vercel-react-view-transitions (MIT), vercel-optimize (MIT), vercel_preview_env_parity, vercel-find-skills, and the vercel-skills wrapper house-rule deltas. Full method and examples live in those sources.
