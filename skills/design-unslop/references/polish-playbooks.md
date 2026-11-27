# Polish Playbooks — the critique + polish method

How to judge a built screen like a design director and how to polish it
afterwards, distilled in own words from the impeccable skill's critique,
polish, new-work, and rubric playbooks (Apache-2.0). This is the method
layer: it tells you **how** to run an assessment and what a good verdict
looks like. The checkable rules live in `references/slop-detector.md`;
the command that runs this method is `critique` / `polish` in
`references/audit-commands.md`. It does not duplicate
`references/design-self-review.md` (the 10-minute self-review) — it runs
after it, with independent eyes.

## First principles

- **The brief wins.** Pinned aesthetics, eras, materials, fonts, and
  palettes are honoured even when they conflict with a pattern warning.
  Redirecting a clear brief toward the reviewer's taste is failure.
- **Refinement preserves; redesign replaces.** Refinement keeps the
  incumbent identity, behaviour, copy, and everything outside scope.
  Redesign keeps product truth, content, function, and constraints, but
  treats the old look as evidence and anti-reference, and replaces the
  whole visual world. Never split the difference into polish on a
  discarded look.
- **Verify by looking.** Judge the rendered result at the sizes it ships
  at. Batch the checks: fix what one look shows before looking again.
- **The floor holds the mechanics; it never picks the direction.** With
  every mechanical check green, spend the page on the committed world —
  and when torn between refined and committed, commit.
- **Loaded symbols stay out of the decoration.** A subject's world does
  not license emblems tied to militarism, supremacy, or hate movements as
  motifs or ornament; reach for that world's neutral forms instead.
  Content that documents such a symbol as fact stays as it is.

## The critique method — two independent assessments, one synthesis

Never one head doing both jobs. Assessment A (design review) and
Assessment B (deterministic scan) run independently and are synthesised
afterwards — not concatenated. Where they agree, say so; where the scan
caught what the review missed, say so; where the scan is a false positive,
name it with the evidence.

- **Assessment A — design review.** Read the source and look at the live
  page. Judge, before seeing any scan output: design specificity (is the
  composition grounded in this product, or could an unrelated product use
  it unchanged?), hierarchy, information architecture, emotional fit,
  discoverability, composition, typography, colour, accessibility,
  states, copy, edge cases. Then score the heuristics, check cognitive
  load, walk the personas (below).
- **Assessment B — deterministic scan.** In this skill the scan is the
  manual run of `references/slop-detector.md` on the render, done by the
  Reviewer with fresh eyes. Report what was scanned (files, URLs,
  viewports) and the counts — never report an empty result as "clean":
  the scan does not judge layout.
- **Single-agent fallback.** If no second agent exists, run A then B
  sequentially in one context and lead the report with
  `single-context (no second agent available)`. A silent single-context
  critique is a failed critique. On native platforms there is no B — the
  design review alone is the complete method; say so in the header.
- **Report first, questions last.** The full report is the deliverable.
  The questions come after it, never before. A run that ends with neither
  targeted questions nor a literal `Questions skipped: <reason>` line is
  incomplete. Skip questions only when the report listed fewer than 3
  priority issues.

## Scoring — Nielsen's 10 heuristics, 0–4 each

Score all ten; a 4 means genuinely excellent, and most real interfaces
land at 20–32 out of 40. Two heuristics may be scored `n/a` on Persuade
and Experience surfaces (7 Flexibility and Efficiency, 10 Help and
Documentation) — or any heuristic that genuinely cannot apply — with a
one-line reason, and the total renormalised to the applicable maximum
(4 × heuristics scored). Never print `/40` over a partial set.

| # | Heuristic | What a low score looks like |
|---|---|---|
| 1 | Visibility of system status | User cannot tell what is happening or what happened |
| 2 | Match between system and the real world | Language, order, and concepts the user does not recognise |
| 3 | User control and freedom | No undo, no exit, a dead end |
| 4 | Consistency and standards | Same thing done two ways; platform conventions broken |
| 5 | Error prevention | The design lets the mistake happen instead of preventing it |
| 6 | Recognition rather than recall | User must remember something the screen could have shown |
| 7 | Flexibility and efficiency of use | No faster path for a returning user (n/a allowed, Persuade/Experience) |
| 8 | Aesthetic and minimalist design | Irrelevant information competing with the task |
| 9 | Help users recognise, diagnose, and recover from errors | Errors that blame, confuse, or offer no recovery |
| 10 | Help and documentation | No help where the task needs it (n/a allowed, Persuade/Experience) |

**Rating bands (read off the percentage when heuristics are n/a):**

| Score | Rating | What it means |
|---|---|---|
| 90%+ (36–40) | Excellent | Minor polish only; ship it |
| 70%+ (28–35) | Good | Address weak areas; solid foundation |
| 50%+ (20–27) | Acceptable | Significant improvements needed before users are happy |
| 30%+ (12–19) | Poor | Major overhaul; core experience broken |
| Below 30% (0–11) | Critical | Redesign needed; unusable as it stands |

## Design specificity verdict — start here

The first section of every critique answers one question: does the result
feel authored for this product, or category-interchangeable? Cover overall
coherence, structural sameness, category-interchangeable choices, and the
missed opportunities for product character. A screen can pass every
mechanical rule and still fail this verdict — that is the most common
failure, and it is a design failure, not a checklist gap.

## Severity — P0 to P3

Tag every issue. If unsure between two levels, ask: would a user contact
support about this? Yes means at least P1.

| Priority | Name | Action |
|---|---|---|
| **P0** | Blocking — prevents task completion entirely | Fix immediately; showstopper |
| **P1** | Major — significant difficulty or confusion | Fix before release |
| **P2** | Minor — annoyance, workaround exists | Fix in next pass |
| **P3** | Polish — nice-to-fix, no real user impact | Fix if time permits |

## Cognitive load — the eight violations

Check the design against each; a failure is a finding, not a style note.

1. **The wall of options** — more than ~4 visible options at a decision point.
2. **The memory bridge** — the user must carry information from one screen to another.
3. **The hidden navigation** — the way forward is not visible where the user is.
4. **The jargon barrier** — internal or technical language the user does not know.
5. **The visual noise floor** — decoration competing with content for attention.
6. **The inconsistent pattern** — the same action looks or behaves differently twice.
7. **The multi-task demand** — the design asks for two things at once.
8. **The context switch** — the user is pulled out of the task to do something else.

## Persona walkthroughs

Walk each persona through the primary action and list what specifically
broke for them — the exact element, not a generic description.

| Persona | Walks in as | Red flags to look for |
|---|---|---|
| Power user | Knows the product, wants speed | No keyboard path, too many clicks for the primary action, forced modal onboarding |
| First-timer | Has never seen it | Icon-only navigation, jargon in errors, no visible help, abandonment at step 2 |
| Accessibility-dependent user | Uses keyboard, screen reader, or zoom | Missing labels, focus traps, contrast failures, motion with no alternative |
| Stress tester | Pushes edge cases | Long names, zero items, huge counts, missing fields break the layout |
| Distracted mobile user | Phone, one hand, poor light | Tiny targets, unreadable at arm's length, gestures that fail |

Add 1–2 personas from the product's own users when they are known; the
five above are the default set.

## Emotional journey

Check the peak–end shape: the strongest moment and the ending are what
the user remembers. Name the emotional valleys (waiting, errors, empty
states) and whether reassurance exists at high-stakes moments (payment,
delete, publish). A screen that is correct but leaves the user anxious
at the moment of commitment has failed its job.

## The polish loop

1. **Critique** — run the method above; the report lists 3–5 priority
   issues, each with what it is, why it matters, a concrete fix, and the
   command that addresses it.
2. **Ask** — the user picks the priority direction, confirms or corrects
   the design intent where the critique found a tonal mismatch, and sets
   the scope (top 3 / critical only / everything). No fixes start before
   this answer unless the user already said to just do it.
3. **Fix** — run the mapped commands one at a time
   (`references/audit-commands.md`), smallest complete change each.
4. **Re-critique** — run the critique again on the fixed screen and
   record the new heuristic total. Keep the history as a trend line
   (e.g. `24 → 28 → 32`, each with its own denominator when the scored
   set differed). A first run has no trend — say so.
5. **Gate** — the Design Gate (`references/design-gate.md`) decides ship.
   A better score does not pass the gate by itself; the gate's own checks
   still run.

## New-work method (when the world is created or replaced)

1. Decide: **preserve** the incumbent world, **expand** it, or **replace**
   it. Missing documentation alone does not make a project greenfield —
   the existing screens are the evidence.
2. If replacing: choose the replacement world from the direction (the
   product's world, not the category's habit), deal 3 themes, the owner
   picks one — see `SKILL.md` workflow step 4. The design-pick rule
   outranks everything in this file.
3. Read the craft floor (`references/slop-detector.md` section A) immediately
   before any UI edit, including small refinements — not for planning-only
   work.
4. Build, then run the critique method above before handoff.

## Report format (critique)

Method line first (dual-agent, single-context, or native design-review
only) · heuristic table with total and band · design-specificity verdict ·
overall impression (one paragraph, gut reaction + single biggest
opportunity) · what's working (2–3, specific) · priority issues (3–5,
each P0–P3 with what / why / concrete fix / command) · persona red flags ·
minor observations · questions to consider · trend line · questions to the
user (or `Questions skipped: <reason>`).

## Honest limits

- Heuristic scores are **judgment, not measurement**. Never present a
  score as a measured metric, a benchmark, or a guarantee. Two reviewers
  may score the same screen differently; the value is the issues found,
  not the number.
- No automated scan, browser overlay, snapshot store, or trend database
  exists in this skill. The trend line is a manual record the reviewer
  keeps; the slop detector is a manual checklist. The engine binary,
  live mode, hook, and doctor are **never** installed or run by this
  skill without the owner's word.
- The method cannot judge whether the product itself is worth building.
  It judges the screen in front of it.

## Provenance

Distilled in own words from the impeccable skill (Apache-2.0,
pbakaus/impeccable): `reference/critique.md` (two assessments, report
structure, scoring bands, severity), `reference/critique-rubric.md`
(cognitive load, heuristics guide, personas), `reference/polish.md`,
`reference/new-work.md`, `reference/new-work-world.md`,
`reference/craft-floor.md` (floor-vs-direction), `reference/routing.md`.
No playbook text was copied; the method was rewritten to route into this
skill's own gate, detector, and roles.
