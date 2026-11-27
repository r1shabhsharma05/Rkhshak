# Vercel Find Skills — discover a skill before building from scratch

Distilled in our own words from vercel-find-skills (the upstream `find-skills` skill). Full method lives in that source. Use when the owner asks "how do I do X", "find a skill for X", "is there a skill for…", or wants a capability that might already exist as an installable skill.

## Workflow
1. **Understand the need.** Name the domain (React, testing, design, deployment), the specific task, and whether it is common enough that a skill likely exists.
2. **Check the leaderboard first.** Before running a CLI search, check the skills.sh leaderboard — it ranks skills by total installs and surfaces the most popular, battle-tested options (e.g. the Vercel agent-skills pack and the Anthropic skills pack for web development).
3. **Search.** `npx skills find [query] [--owner <owner>]` — specific keywords beat vague ones ("react testing" over "testing"); try alternative terms if the first search misses ("deployment" if "deploy" misses). Common categories: web development, testing, DevOps, documentation, code quality, design, productivity, workflow, automation, git.
4. **Verify quality before recommending — never recommend on search results alone.**
   - Install count: prefer 1K+ installs; treat anything under 100 with caution.
   - Source reputation: official sources (vercel-labs, anthropics, microsoft) beat unknown authors.
   - Repo stars: a skill from a repo with under 100 stars gets skepticism, not a recommendation.
5. **Present options.** For each candidate: skill name and what it does, install count and source, the install command, and a link to learn more.
6. **Offer to install — install only on the owner's word.** `npx skills add <owner/repo@skill> -g -y` (`-g` installs at user level, `-y` skips confirmation). Telemetry off for every CLI command (`DISABLE_TELEMETRY=1 DO_NOT_TRACK=1`). Never install globally into a system prefix.

## When no skill is found
1. Say so plainly — no skill was found for that need.
2. Offer to help with the task directly from general capability.
3. Suggest the owner could create their own (`npx skills init my-xyz-skill`) if it is something they do often.

## Hard rules
- Install only on the owner's explicit word for that specific skill. Discovery is not installation.
- Never present an unverified skill as battle-tested — report the install count, source, and stars you actually found, and say when you could not verify them.
- Never invent a skill, a command, or an install count. If the search returns nothing, that is the answer.

## Honest limits
- Install counts and stars are popularity signals, not quality proof — a popular skill can still be wrong for this codebase.
- The leaderboard and search index change; a skill absent today may exist tomorrow, and a listed skill may be abandoned.
- Skills are upstream code: read the skill before following it, and the owner's standing rules win on any disagreement.

## Provenance
Distilled in our own words from vercel-find-skills (upstream `find-skills`). Full method and examples live in that source.
