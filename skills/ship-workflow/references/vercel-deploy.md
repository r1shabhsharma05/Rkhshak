# Vercel Deploy — get a project live, and into the best long-term setup

Distilled in our own words from deploy-to-vercel (MIT) and the vercel-skills wrapper house rules. Full method lives in those sources. The goal is not just one deploy: it is the project linked to Vercel with git-push deploys. Every method below moves the project closer to that state.

## Hard gate — read first
- Deploy only on the owner's explicit word for that specific change. Preview by default; production (`--prod`) only on explicit word.
- The no-auth `vercel deploy --temporary` is a public deploy with a claim URL and an expiry — never run it without the owner's word, even though upstream says not to ask first.
- Ask before pushing to git. Never push without explicit approval.
- After any deploy: probe the deployed URL live and run the real flow (see `references/vercel.md`). A returned link is not a verified deploy.

## Step 1: Gather project state — all four checks before choosing a method
```bash
git remote get-url origin 2>/dev/null
cat .vercel/project.json 2>/dev/null || cat .vercel/repo.json 2>/dev/null
vercel whoami 2>/dev/null
vercel teams list --format json 2>/dev/null
```

### About the `.vercel/` directory
- `.vercel/project.json` — created by `vercel link` (single-project linking). Holds `projectId` and `orgId`.
- `.vercel/repo.json` — created by `vercel link --repo` (repo-based linking). Holds `orgId`, `remoteName`, and a `projects` array mapping directories to project IDs.
- Either file means the project is linked. Check for both.
- **Do NOT** use `vercel project inspect`, `vercel ls`, or `vercel link` to detect state in an unlinked directory — without a `.vercel/` config they interactively prompt or, with `--yes`, silently link as a side-effect. Only `vercel whoami` is safe to run anywhere.

### Team selection
- Multiple teams: present all team slugs as a bulleted list and ask which one. Once the owner picks, proceed immediately — do not ask for additional confirmation.
- Pass the team slug via `--scope` on all subsequent CLI commands (`vercel deploy`, `vercel link`, `vercel inspect`, etc.).
- If the project is already linked, the `orgId` in `.vercel/` fixes the team — do not ask again. One team or a personal account: skip the prompt.

## Step 2: Choose a deploy method

### Linked + git remote → git push (the ideal state)
1. Ask before pushing.
2. Commit and push (small reviewable commit, lowercase human message; never blind `git add .`).
3. Vercel builds from the push. Non-production branches get preview deployments; the production branch gets a production deployment.
4. Retrieve the preview URL (CLI authenticated): `sleep 5`, then `vercel ls --format json` — the latest entry's `url` field. If the CLI is not authenticated, tell the owner to check the dashboard or the commit status checks.

### Linked + no git remote → `vercel deploy`
```bash
vercel deploy [path] -y --no-wait
```
`--no-wait` returns immediately with the deployment URL instead of blocking on the build. Check status with `vercel inspect <deployment-url>`. Production only on explicit word: `vercel deploy [path] --prod -y --no-wait`.

### Not linked + CLI authenticated → link first, then deploy
1. Ask which team (list slugs; skip if one team / personal account).
2. Tell the owner what will happen; do not ask for separate confirmation to link.
3. With a git remote, prefer repo-based linking — it matches by remote URL, not directory name:
   ```bash
   vercel link --repo --scope <team-slug>
   ```
   Without a remote: `vercel link --scope <team-slug>` (prompts to select or create a project).
4. Then deploy by the best method: git push if a remote exists, else `vercel deploy [path] -y --no-wait --scope <team-slug>` + `vercel inspect <url>`.

### Not linked + CLI not authenticated → install, auth, link, deploy
1. Install the CLI (never bare global install into a system prefix — use the user-local prefix or `npx`).
2. `vercel login` — the owner completes auth in their browser. If login is impossible (non-interactive environment), go to the no-auth fallback below.
3. Ask which team, link (with `--repo` if a remote exists), deploy by the best method.

### No-auth fallback — `vercel deploy --temporary`
```bash
npx vercel@latest deploy [path] --temporary -y
```
- No account needed. The CLI builds locally, deploys to a temporary production URL, and prints a claim URL plus expiry. Rerunning in the same directory redeploys the same temporary project until it expires.
- Does not work in CI or in a directory already linked to a Vercel project.
- Tell the owner: the deployment URL, the claim URL, and the expiry. "Don't share the claim link."
- Gated: public deploy, owner's word required (see hard gate above).

## Output — always show the deployment URL
- Git push: from `vercel ls --format json`, or dashboard / commit checks if the CLI is not authenticated.
- CLI deploy: the URL from `vercel deploy --no-wait`; check build status with `vercel inspect <url>` and report it.
- No-auth fallback: deployment URL, claim URL, expiry.
- Then probe the URL live (hard gate) and report the probe result with the URL, not the URL alone.

## Troubleshooting
- **Network egress error (sandboxed agent):** the deploy needs `*.vercel.com` and `registry.npmjs.org` allowed; tell the owner the exact domains and retry after they allow them. Escalate network access only for the deploy command itself, never for the availability check — and only with the owner's word.
- **CLI auth failure:** fall back to the no-auth path only with the owner's word (it is a public deploy).
- **Build failure:** read the build logs (`vercel inspect <url> --logs`); common causes are missing dependencies, missing env vars, or framework misdetection (check `vercel.json`).

## Done criteria
- Deployment URL returned, build status checked, live probe of the real flow passed, URL + probe result reported together. A deploy with no live probe is not done.

## Honest limits
- Git-push deploys need push access and a linked repo; without either, the CLI path is the only route.
- Temporary deployments expire and cannot be claimed after expiry; they are not a substitute for a linked project.
- CLI behaviour and flags change across versions — the installed CLI's help is authoritative when a flag disagrees with this ref.

## Provenance
Distilled in our own words from deploy-to-vercel (MIT) and the vercel-skills wrapper house rules (preview by default, production only on explicit word, temporary deploy gated, always probe live). Full method and examples live in those sources.
