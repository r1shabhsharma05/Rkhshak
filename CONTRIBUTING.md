# Contributing to Rkhshak

Rkhshak is a collection of agent skills: plain `SKILL.md` files (name +
description frontmatter) plus `references/` checklists. No build step, no
dependencies. If you can write clear instructions and prove they work, you
can contribute.

New here? Start with an issue labelled
[`good first issue`](https://github.com/r1shabhsharma05/Rkhshak/labels/good%20first%20issue).
Comment on the issue before starting so two people do not do the same work.

## Ways to contribute

1. **Improve an existing skill** - clearer triggers, a worked example, a
   missing edge case, a wrong or stale instruction fixed.
2. **Propose a new skill** - open a "New skill proposal" issue first and get
   a yes before writing it. A skill that duplicates an existing one will be
   asked to merge into it instead.
3. **Fix docs** - README, this file, broken links, typos that change meaning.

## Skill structure

Every skill lives in `skills/<skill-name>/`:

```text
skills/<skill-name>/
  SKILL.md          required, the skill itself
  references/       optional checklists the SKILL.md points to
```

`SKILL.md` starts with frontmatter. The name must match the folder, and the
description must say what the skill does **and when to use it** - agents pick
skills by that description, so vague descriptions never trigger:

```markdown
---
name: my-skill
description: "What it does, in one or two sentences. Use when <the situations that should trigger it>."
---

# My Skill

## Purpose
What problem this solves and for whom.

## When to use it
- Concrete situations.

## When NOT to use it
- Situations where another skill, or no skill, is right.

## Example
One worked example: input situation, what the skill makes the agent do,
what good output looks like.

## Workflow
1. **First step.** What to do, concretely enough to follow without guessing.
2. **Second step.** ...

## References
| File | What it covers |
|---|---|
| `references/checklist.md` | ... |

## Rules
- The non-negotiables. Short, testable, no filler.
```

Rules for the writing itself:

- **Actionable, not aspirational.** "Check the auth on every route" beats
  "be careful about security". A reader should never have to guess the step.
- **No duplication.** If another skill already teaches it, point to that
  skill instead of re-teaching it.
- **Evidence over claims.** Where a step can be verified, say how: the test
  to run, the output to look for, the probe that proves it.
- **Honest limits.** Say what the skill cannot do. Fake numbers, fake
  testimonials, and invented benchmarks get a PR closed.
- **Own words.** Distilled methods are welcome with attribution in a
  Provenance note; copied text is not. Check the source licence first.

## Security skills have a higher bar

`security-audit`, `security-fix`, `pentest`, and `bug-hunt` tell agents how
to attack and defend real systems, so they are reviewed harder:

- Authorized targets only. Any instruction that helps test a system the
  user does not own or lacks written permission for will not merge.
- No advice that weakens security to make an error go away: no disabling
  auth, no wildcard CORS, no "just turn off verification".
- Every fix pattern must be server-side and complete, not a UI hide.
- If you are not sure a technique is safe or correct, say so in the PR.
  Uncertain security advice is worse than no advice, and it will not merge
  until it is certain.

To report a security issue, follow [SECURITY.md](SECURITY.md). Do not post
exploit details in a public issue.

## Before you open a PR

Run the validator. It checks frontmatter, description length, broken links,
unreferenced reference files, duplicate workflow steps, README/AGENTS
listings, and possible secrets:

```bash
python3 scripts/validate_skills.py
```

Errors must be zero. Warnings (missing example, missing "when NOT to use")
are worth fixing too - several open issues exist for exactly those.

Also:

- A new skill must be added to the skills table in `README.md` **and**
  `AGENTS.md` in the same PR. The validator enforces this.
- Never commit a key, secret, token, or `.env` file, in any PR, ever.
- Keep the PR to one skill or one topic. Small PRs get reviewed fast;
  mega-PRs wait.
- Commit messages: lowercase, short, human, saying what changed.

## Review process

1. CI runs the validator on every PR.
2. A maintainer reads the whole diff. For skill changes, expect questions
   like "what does the agent do differently because of this line?" - if the
   answer is nothing, the line goes.
3. Changes requested are normal, not rejection. Address them in the same PR.
4. Merged contributors are credited in the README contributors section and
   in release notes.

## Licence

By contributing you agree your contribution is licensed under the MIT
licence that covers this repo.
