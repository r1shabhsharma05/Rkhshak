# Vercel CLI with Tokens — auth, env vars, domains, logs

Distilled in our own words from vercel-cli-with-tokens (MIT) and the vercel-skills wrapper house rules. Full method lives in those sources.

## Hard gate — read first
- **Tokens via Secure Vault only.** Never type a token in chat, never write one into a file, a URL, or git, never pass it as a `--token` flag. Flags leak into shell history and process listings; the CLI reads `VERCEL_TOKEN` from the environment natively.
- If a step says "ask the user for a token", use the secure entry flow instead. A token can be created at the Vercel dashboard token page.
- Default to preview deployments. Production only on explicit word.
- Ask before pushing to git, before any paid change, before any destructive change.
- Do not modify `.vercel/` files directly — the CLI manages them. Reading them (e.g. to verify `orgId`) is fine.
- Never print a full secret. Show only its first 4 characters + file:line.

## Step 1: Locate the token — in this order
1. **`VERCEL_TOKEN` already in the environment** — `printenv VERCEL_TOKEN`. If set, go to Step 2.
2. **Token in a `.env` file under `VERCEL_TOKEN`** — `grep '^VERCEL_TOKEN=' .env`, then export it.
3. **Token in a `.env` file under a different name** — tokens typically start with `vca_`; `grep -i 'vercel' .env`, identify the variable, export it as `VERCEL_TOKEN`.
4. **No token found** — secure entry flow. Never invent a token, never reuse a token from another account.

## Step 2: Locate the project and team
- Check the environment (`VERCEL_ORG_ID`, `VERCEL_PROJECT_ID`) and `.env` for Vercel variables.
- From a project URL (`https://vercel.com/<team>/<project>`), the first path segment is the team slug.
- **`VERCEL_ORG_ID` and `VERCEL_PROJECT_ID` must be set together** — setting only one errors. Together they let the CLI target the project without `vercel link` and skip `.vercel/` entirely.
- Verify scope with `vercel whoami --scope <team-slug>` when the team is in doubt.

## CLI setup
- Ensure the CLI is installed and up to date; never bare-install globally into a system prefix — use the user-local prefix or `npx`.
- `vercel --version` to confirm.

## Deploying
- **Quick deploy (project ID known, no linking needed):** `vercel deploy -y --no-wait`; with scope: `vercel deploy --scope <team-slug> -y --no-wait`. Production only on explicit word: add `--prod`. Check status: `vercel inspect <deployment-url>`.
- **Full flow (no project ID, need to link):** check state first (git remote; `.vercel/project.json` or `.vercel/repo.json`). Link with a remote: `vercel link --repo --scope <team-slug> -y` (matches by remote URL — more reliable than plain `vercel link`, which matches by directory name). Without a remote: `vercel link --scope <team-slug> -y`. Link to a named project: `vercel link --project <project-name> --scope <team-slug> -y`. If already linked, verify `orgId` matches the intended team.
- **After linking:** git push if a remote exists (ask before pushing; retrieve the URL from `vercel ls --format json --scope <team-slug>`), else CLI deploy.
- **Remote repo, not cloned locally:** clone, `vercel link --repo --scope <team-slug> -y`, then git push (if push access) or CLI deploy.
- **Detection safety:** never run `vercel project inspect` or `vercel link` in an unlinked directory to detect state. `vercel ls` is safe (defaults to all deployments for the scope); `vercel whoami` is safe anywhere.

## Managing environment variables
```bash
echo "value" | vercel env add VAR_NAME --scope <team-slug>                 # all environments
echo "value" | vercel env add VAR_NAME production --scope <team-slug>      # one environment
vercel env ls --scope <team-slug>
vercel env pull --scope <team-slug>                                        # to local .env.local
vercel env rm VAR_NAME --scope <team-slug> -y
```
- Secret values go through the secure entry flow, never typed in chat or written into a file by hand.
- A build-time variable changed after a build does nothing until redeploy — see preview parity in `references/vercel.md`.

## Inspecting deployments
```bash
vercel ls --format json --scope <team-slug>   # recent deployments
vercel inspect <deployment-url>               # one deployment
vercel inspect <deployment-url> --logs        # build logs (CLI v35+)
vercel logs <deployment-url>                  # runtime request logs (live follow; --no-follow for a snapshot)
```
Use `--format json` when structured output feeds a follow-up step; use `-y` on commands that prompt, to avoid interactive blocking.

## Managing domains
```bash
vercel domains ls --scope <team-slug>
vercel domains add <domain> --scope <team-slug>            # linked or env-linked directory
vercel domains add <domain> <project> --scope <team-slug>  # unlinked directory
```

## Plan changes — ask first, always
- Upgrades bill a real card; downgrades remove seats. Confirm the resource's local name first (`stripe projects status --json`), then run the change only on the owner's word.
- Pro (as documented upstream): a monthly platform fee including usage credit, faster build machines, 1 deploying seat + unlimited read-only Viewer seats, higher included transfer/request allocations, paid add-ons (SSO, observability, analytics). Verify current pricing in the live docs before quoting a figure — never quote a price from memory.

## Troubleshooting
- **Token not found:** `printenv | grep -i vercel`, `grep -i vercel .env`.
- **Authentication error:** token may be expired/invalid — verify with `vercel whoami`, then secure-entry a fresh token.
- **Wrong team:** verify scope with `vercel whoami --scope <team-slug>`.
- **Build failure:** `vercel inspect <url> --logs` — missing dependencies, missing env vars, framework misconfiguration (`vercel.json`; Vercel auto-detects from `package.json`).
- **CLI not installed:** install via the user-local prefix or `npx`.

## Done criteria
- The command ran against the intended project + team (scope verified), the token never appeared in a command line, chat message, file, or URL, and the result (deploy URL, env list, logs) was reported with the scope it belongs to.

## Honest limits
- Token auth cannot fix a wrong-team or wrong-project mistake — scope is verified by reading, not by assuming.
- CLI versions change flags and minimum versions (`vercel inspect --logs` needs CLI v35+); the installed CLI's help is authoritative.
- Pricing and plan contents change — verify in the live docs before quoting.

## Provenance
Distilled in our own words from vercel-cli-with-tokens (MIT) and the vercel-skills wrapper house rules (env-var tokens only, secure entry, preview by default, ask before push/paid/destructive). Full method and examples live in those sources.
