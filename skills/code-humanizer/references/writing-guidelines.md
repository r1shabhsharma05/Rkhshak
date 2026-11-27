# Writing Guidelines — docs and prose review checklist

Distilled in our own words from the Writing Guidelines (upstream `vercel-labs/writing-guidelines`, fetched live from its command source). The upstream source is the authority when this ref and the live guidelines disagree — fetch fresh before a review when the guidelines may have changed. Use when asked to review docs, check writing style, audit prose, or check a page against the writing handbook. Run it as part of a docs review; for code-adjacent prose (comments, commit messages, READMEs, error messages) it composes with `references/prose-tells.md`, `references/readme-docs-voice.md`, `references/commit-messages.md`, and `references/error-messages.md` — this ref governs docs pages, those govern code prose.

## How to run a review
1. Take the files or pattern given (or ask which files to review — never guess the scope).
2. Read the files, check them against every section below.
3. Output findings grouped by file, in `file:line` format, terse — state the issue and the location, skip explanation unless the fix is non-obvious. No preamble. A file with no findings gets a `✓ pass` line.

## Planning & content type
- Every page has a plan (overview, goal, audience, content plan, open questions) referenced or linked.
- Content type declared in `meta.contentType`: `Tutorial`, `How-to`, `Reference`, `Conceptual`, `Troubleshooting`, or `Landing`.
- Title is user-shaped (the user's question), not feature-shaped (the engineer's name).
- One page, one job: tutorial OR how-to OR reference — not three at once.
- Goal is verb-driven and testable ("configure", "explain", "debug").
- Multi-audience pages: short shared opener, then technical subsections.

## Voice & tone
- Active voice. Mental test: append "by monkeys" — if the sentence still parses, rewrite it.
- Direct address: `you`, never `the user` or `one can`. Imperative for steps: "Click **Add Project**", not "You will need to click **Add Project**".
- Sentences under 20 words target; contractions encouraged (`you'll`, `it's`); present tense unless describing future behaviour.
- Limit `we`: only for deliberate product actions ("we recommend", "we deprecated"), never as a stand-in for "you".
- No rhetorical questions. Second-read test: read each sentence once at speech pace — if you re-read to parse it, name the subject, the action, and the consequence; kill metaphor verbs and pronouns reaching back several sentences.

## Banned words
- `easy`, `simple`, `quick`: pressure on the reader, reads as marketing — replace with concrete description ("one command", "default settings", "most projects don't need this").
- `very`, `just`, `really`: filler — cut or rewrite.

## Concision
- Earn every detail: cut a number, name, or implementation detail if a more general phrasing would not change the reader's understanding or action.
- Weasel words → a specific number or claim (`significantly`, `many`, `often`, `typically`, `generally`).
- Vague quantifiers: no `near-zero`, `sub-second`, `most requests` — give the figure and cite it.
- Filler/metaphor verbs → the literal step (`moves through`, `lands`, `carries`, `hits`).

## AI-generated tells — flag these
- Summary-style transitions: never open a paragraph by recapping the last one (`With this setup complete…`, `Now that we've explored…`); pivot straight to the next point (`In practice…`, `The catch is…`).
- Stop-start sentences: do not split one dependent idea into choppy fragments; short sentences for emphasis are fine.
- Spec-sheet voice: rewrite sentences that read like a system reading a datasheet (`provides`, `is configurable`, `is explicitly labeled`).
- Cold-open paragraphs: a body paragraph whose first sentence works as a standalone heading has no antecedent — carry the prior subject forward (`Because…`, `Once…`).
- Personified artifacts: machines do not perform human-physical actions (`hand the browser a URL` → `the browser fetches the URL`).
- Reused framing: the angle must come from this page, not a template (`The question most teams face is whether…`).

## Tone, by content type
- **Tutorial:** warm, encouraging, predictable structure, no traps.
- **How-to:** terse, direct (reader is mid-task).
- **Reference:** neutral, exhaustive, quotable.
- **Conceptual:** explain like the reader will teach it back; examples and analogies welcome.
- **Troubleshooting:** empathetic but not apologetic; acknowledge, then fix.

## Headings
- Sentence case for page headings (`H1`–`H3`): "Configure environment variables", not "Configure Environment Variables". Title case for nav labels.
- `meta.title` becomes the `H1`; `meta.navLabel` becomes the sidebar entry.
- Subheadings descriptive, not cute: "Caveats when self-hosting on Cloudflare", not "Caveats". A reader should guess the section content from the heading alone.

## Structure
- Every page opens with a one-paragraph TL;DR of what it covers; every major section opens with a summary sentence.
- Acronyms spelled out on first use; define every term the first time it is used (link to its conceptual page).
- Reference docs organised by surface; education docs by reader task.
- Paragraphs 2–4 sentences; split anything longer or covering two ideas.

## Lists
- Three or more list-shaped items in a paragraph: convert to a list. Bulleted for unordered, numbered for ordered (lifecycles, sequential steps). Always introduce a list with a colon.
- No periods at the end of list items unless they are full sentences.
- Bold/description format: `- **Term**: description here` (colon after the bold term).

## Code
- Code blocks need a language tag; TypeScript is the default for new code unless the surface is genuinely language-agnostic.
- Multi-step flows wrapped in `<Steps/>`; highlight load-bearing lines; ≤80 columns per line; ≤25 lines per snippet (split longer blocks with prose).
- Omit defaults; do not repeat variable definitions, use a shared var. Minimal comments in code blocks — prefer prose explanation.
- Explain what every code block does in prose (never drop and run); never end a guide by referencing a full example file — the guide is the deliverable.

## Placeholders
- Text placeholders: `snake_case`, descriptive (`your_access_token_here`) — double-click selectable before pasting.
- Number placeholders: count up (`1234567890123`) — recognisably fake, predictable.
- Never `<TOKEN>`, `xxx`, `your-token`, or generic ALL_CAPS.

## Data sizes & units
- Space + uppercase unit: `64 KB`, `5 KB`, `200 ms`. Exception: seconds is bare (`30s`). Consistent across the corpus so readers build scanning habits.

## Money & pricing pages
- Uncompromising detail: err on "too much". Use tables for pricing. Never assume the reader knows the pricing model or whether their workload counts as one invocation or several. Clarity and transparency above all else.

## Emphasis
- **Bold** means a UI element or a critical fact — never emphasis-for-emphasis-sake. Reaching for bold for tone means the sentence is weak; rewrite it.
- `Inline code` for paths, file extensions, identifiers, short snippets. Rule: if it would look weird without a monospace font, monospace it.

## Punctuation & typography
- Never em dashes (`—`) or dashes (`-`) as punctuation; use colons, commas, periods, or rephrase.
- Curly quotes `"` `"` and `'` `'`, not straight ones; ellipsis `…`, not three dots; loading states end with `…` (`Loading…`, `Saving…`).
- Non-breaking spaces in `10&nbsp;MB`, `⌘&nbsp;K`, brand names; `&` over "and" only where space-constrained (nav labels, buttons).

## Source formatting
- Do not hard-wrap paragraphs: one paragraph is one line in source, let the editor wrap.
- One blank line before headings; one blank line before and after code blocks.
- No `---` horizontal rules between sections; no extra blank lines between elements that are not paragraph breaks.

## Links
- Define every term the first time it appears, link to its conceptual page.
- Anchor text names the destination; never bare URLs or `here`/`link`.
- Link to canonical product docs where relevant. Dashboard deep links use the standard format.

## Models in examples
- Always use the latest model strings in examples; never an outdated model string. Verify the current string before writing one — model names change and this ref will go stale.

## AI workflow
- You are accountable for the content you produce, however it is created. You are the final arbiter; the model proposes, you dispose.
- Hold technical accuracy to a high standard: docs are also consumed by language models — wrong docs train wrong models.
- Use only enterprise models that do not train on your data (especially for unreleased products).
- Disclose AI use in the PR (model + prompts if useful). Plan first by hand; the plan is the spec the model works against. Use plan-mode before letting the model write. Tell the model to follow `AGENTS.md` and the linting checklist.
- Run a test prompt against the preview: "given this plan's goal, can the model complete the task using only this page?" Final human review always.

## Quality checklist — required boxes are non-negotiable
- **Findability:** sidebar bucket set via `meta.category`; UI links to docs from any dashboard surface that exposes the feature.
- **Accuracy:** code samples actually run; screenshots map 1:1 to the current UI.
- **Relevance:** code samples included where applicable (TypeScript first; `<Steps/>` for multi-step flows).
- **Clarity:** overview addresses who/what/where/why; high-level use cases laid out; quickstart for new products; prerequisites on tutorials; steps detailed, not vague; visual aids in confusing sections; simplest path recommended when several exist.
- **Completeness:** limits documented; all-limits tables updated; content plan followed and goals addressed.
- **Readability:** nav names scannable, action verbs; content types accurate; subheadings descriptive; topics start with summaries; code blocks formatted correctly; active voice where warranted.

## Review
- PR description links to the content plan, lists what to review, links the preview URL. Ping the team via the PR link, not the plan or preview directly.
- Author is accountable, not the reviewer; reviewers are liberal with approvals. Suggestion comments for small text fixes; preview comments for anything bigger. Disagreement is fine — reject with a one-line reason and move on.

## Anti-patterns — flag these
Em dashes or dashes as punctuation · `easy`, `simple`, `quick` describing reader actions · passive voice ("by monkeys" test) · Title Case in page headings · generic placeholders (`<TOKEN>`, `xxx`, `your-token`, `ABC123`) · code blocks without a language tag · JS examples where TypeScript is the convention · code blocks over 25 lines without prose between · hard-wrapped prose paragraphs · `---` rules between sections · single-generic-word subheadings (`Overview`, `Caveats`, `Notes`) · bold for emphasis instead of a UI element or critical fact · page or section without an opening summary · straight quotes instead of curly · three dots instead of `…` · acronyms before being spelled out · bare unit numbers (`64KB`, `5kb`, `200MS`) · "we" standing in for "you" · rhetorical questions · filler words (`very`, `just`, `really`, `simply`) · references to "the full example file at the end of the guide" · outdated model strings · hardcoded date/number formats instead of `Intl.*` in samples · "Loading..." instead of "Loading…" · summary-style transitions recapping the previous paragraph · stop-start fragments · spec-sheet voice · cold-open body paragraphs · personified artifacts · reused/template framing · weasel words · vague quantifiers without a cited figure · filler/metaphor verbs · sentences needing a second read · paragraphs over 4 sentences or covering two ideas · bare URLs or `here`/`link` as anchor text.

## Output format
```text
## content/docs/sandbox.mdx

content/docs/sandbox.mdx:1 - missing meta.contentType
content/docs/sandbox.mdx:12 - title "Vercel Sandbox" is feature-shaped, not user-question
content/docs/sandbox.mdx:24 - passive voice ("the sandbox is created...")
content/docs/sandbox.mdx:31 - banned word "easy"
content/docs/sandbox.mdx:47 - "..." → "…"

## content/docs/other.mdx

✓ pass
```

## Honest limits
- Model strings, dashboard link formats, and doc-surface conventions go stale fastest — verify against the live docs before applying them.
- This ref governs docs pages; it does not override the code-humanizer prose rules for comments, commit messages, and error messages where those are stricter or more specific.
- A checklist pass is not a quality pass: a page can satisfy every box and still be unclear. The second-read test and the test-prompt check are the real bar.

## Provenance
Distilled in our own words from the Writing Guidelines (upstream `vercel-labs/writing-guidelines` command source, fetched live). Full rules and output format live in that source.
