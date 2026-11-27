# Audit Commands — the 24 commands, grouped

The impeccable skill's 24 commands, distilled in own words (Apache-2.0
source). A command is a named job with a fixed scope: run the one that fits,
finish it, report, stop. Never auto-run a command the user did not ask for —
with no argument, ask what they want (see Routing). Each command routes into
this skill's own references where one exists; where none exists, the
command's own method below is the whole of it.

## The four visitor modes (pick before any command runs)

The mode names what the visitor's success looks like on **this surface**,
not the product. A tool's landing page is Persuade; the same tool's docs
are Read.

| Mode | Visitor succeeds by | Ambition shows as |
|---|---|---|
| **Persuade** | Deciding and acting (landing, marketing, pricing, campaigns) | Bold, distinct work with a point of view |
| **Operate** | Completing a task (app UI, dashboards, editors, settings, tools) | Precision, restraint, scanability, native expectations |
| **Read** | Understanding something (docs, articles, guides, changelogs) | Structure for comprehension first |
| **Experience** | Being inside the work (galleries, showcases) | The artifact leads; the interface recedes |

Scale ambition to the mode. On Operate and Read, a familiar pattern the
visitor already knows earns its place; on Persuade and Experience, the work
must carry a point of view.

## Build — make the thing (or its plan)

| Command | Job | Must NOT do | Routes to |
|---|---|---|---|
| `shape` | Discover what should be made and how it should work; return a confirmed design brief, **no code, no visual direction yet**. Interview first; cadence is questions, then stop. | Write code or pick a visual direction before the brief is confirmed. | `references/art-direction.md` for the idea once the brief exists; the direction in `SKILL.md` |
| `init` | Capture durable product truth (what the product is, who it is for, what it must never claim) so later work has one authority. It does not invent a visual world. | Invent a visual world, or create a competing authority next to the project's `design.md`. In this skill, product truth lives in the direction + `design.md` (`references/design-system-lock.md`). | `references/design-system-lock.md` |
| `document` | Record the incumbent visual system as a design document (tokens normative, prose as context) so later screens stay on-brand. | Redesign while documenting; invent tokens the code does not use. | `references/design-system-lock.md`, `references/design-tokens.md` |
| `extract` | Find reusable patterns, components, and tokens in the built UI and consolidate them into the design system. | Create a design system where none exists yet — ask where it should live first. | `references/design-tokens.md`, `references/component-libraries.md` |
| `craft` | Deprecated alias for an ordinary new-work request. Adds nothing. | — (route as a normal new build) | Mode A workflow in `SKILL.md` |

## Evaluate — judge before changing

| Command | Job | Must NOT do | Routes to |
|---|---|---|---|
| `critique` | Two independent assessments, then one synthesised report (method in `references/polish-playbooks.md`): a design review (specificity, heuristics, cognitive load, personas) and a deterministic scan (this skill: `references/slop-detector.md` on the render). Report first, questions last, never the reverse. | Run both assessments in one head and call it a critique; show findings before synthesis; end with neither questions nor a `Questions skipped: <reason>` line. | `references/polish-playbooks.md`, `references/slop-detector.md`, `references/design-self-review.md` |
| `audit` | Systematic **technical** checks, scored 0–4 per dimension: accessibility, performance, theming, responsive. Document only — do not fix. | Fix issues inside the audit, or judge design taste here (that is `critique`). | `references/accessibility-checklist.md`, `references/wcag-checklist.md`, `references/performance-budget.md`, `references/responsive-checklist.md`, `references/design-gate.md` |

## Refine — improve what exists, keep its identity

Refinement preserves the incumbent identity, behaviour, and copy. Ask
before replacing factual copy or adding claims. (Redesign replaces the
world instead — never split the difference into polish on a discarded look.)

| Command | Job | Must NOT do |
|---|---|---|
| `polish` | Final quality pass before shipping: run the critique's priority issues, the slop detector, and the gate checklists, in that order. | Ship on a polish pass alone — the Design Gate still decides. |
| `bolder` | Amplify a safe or bland design: raise one part to the conviction the rest already implies. Scope is sovereign — only the named part changes. | Reach for more effects; that is the opposite of bold. Rebuild anything the brief did not name. |
| `quieter` | Tone down an aggressive or overstimulating design: remove the loudest element first, then re-check hierarchy. | Mute everything into a grey blur; keep one dominant thing. |
| `distill` | Strip to essence: remove complexity, merge related actions, one primary action, 1–2 decorative colours plus neutrals, one font family, 3–4 sizes, no nested cards. | Remove something the user needs to complete the task. |
| `harden` | Production-ready: errors, empty/loading states, i18n, edge cases, worst-case data. | Call a screen done while a state is unhandled. |
| `onboard` | First-run flows and empty states: get the user to first value as fast as possible, not to teach the product. | Build a tour that delays the moment the product proves itself. |

`harden` routes to `references/content-states.md` and
`references/stress-test-ui.md`; `onboard` to `references/screen-templates.md`
and `references/content-states.md`; `distill` to `references/unslop-passes.md`
(subtract first).

## Enhance — add one capability to an existing surface

Each enhance command works **inside the established visual world**; none of
them replaces the identity unless the user asked for that.

| Command | Job | Must NOT do |
|---|---|---|
| `animate` | Add purposeful motion: explain state, relationship, hierarchy, or create one authored moment the surface earned. | Decoration without purpose; identical entrances per section. |
| `colorize` | Add strategic colour to a monochromatic UI: colour as hierarchy, meaning, atmosphere. Rarity gives an accent force. | Replace brand/semantic conventions or the visual world under the guise of colour. |
| `typeset` | Improve typography hierarchy and fonts inside the world. Persuade/Experience may let display type carry the voice; Operate/Read put stability, scanability, and measure first. | Swap the identity's typeface as a side effect. |
| `layout` | Fix spacing, rhythm, and visual hierarchy. Diagnose the structural problem before moving boxes. | Shuffle boxes without a diagnosis. |
| `delight` | Add personality at moments that earn it: a useful interaction, a humane response, an unexpectedly considered detail. On Operate/Read, concentrate it at first use, completion, recovery, mastery. | A layer of generic whimsy. |
| `overdrive` | Push past conventional limits — only after the user asks for it by name, and only with a proposal first (what will be pushed, what stays untouched). | Rebuild the surface as a demo of effects. |

`animate` routes to `references/motion-system.md` and
`references/animation-techniques.md`; `typeset` to
`references/typography-color-system.md`; `layout` to
`references/layout-grid.md`; `colorize` to
`references/typography-color-system.md` (palette method).

## Fix — repair one named problem

| Command | Job | Must NOT do | Routes to |
|---|---|---|---|
| `clarify` | Rewrite unclear interface text so users understand what happened, what matters, and what to do next. Read the whole interaction path, not isolated strings. Preserve factual meaning, terminology, and brand voice. | Change what the product claims. | `references/ux-writing.md` |
| `adapt` | Adapt a design to a different context (screen size, device, platform, use case). Adaptation is rethinking the experience for the new context, not scaling it. | Treat adaptation as scaling. | `references/responsive-checklist.md`, `references/platform-design.md`, `references/mobile-app-design.md` |
| `optimize` | Diagnose and fix UI performance: measure the actual bottleneck for **this** interface first, fix it, measure again. | Optimise what is not slow. | `references/performance-budget.md` |

## Iterate — variants in the browser (NOT available in this skill)

| Command | Job | Status here |
|---|---|---|
| `live` | Pick elements in the browser, iterate on variants hot-swapped through the dev server. | **Excluded.** Needs the engine binary, a dev server with HMR, and a browser overlay. None is installed or invoked by this skill. Offer `bolder` / `quieter` / `polish` on the source instead. |
| `generate` | Name an element, a direction, and a count; cycle through variants in the browser and pick one. | **Excluded.** Same reason as `live` — it is the fast lane into live mode, and live mode does not exist here. |

Also excluded, same reason (engine tooling, never installed or run without
the owner's word): the detector hook (`hooks`), drift repair (`doctor`),
the foundations walkthrough, and command pinning. Their **methods** are
covered above by hand: the hook's per-edit tier is the immediate tier in
`references/slop-detector.md`; drift repair is the regression comparison in
`references/design-regression.md`.

## Routing

- **No argument / unclear request:** present the choice; never auto-run a
  command. The user names the job, or picks from the groups above.
- **Explicit or clearly implied command:** run that command's method and
  stop at its done criteria.
- **Two commands fit:** ask once, then run the one picked.
- **A workflow question** ("which command for X?"): answer from this table,
  do not run anything.

## Roles and the independence rule

`critique` and `audit` are Reviewer jobs in this skill's multi-agent roles
(`SKILL.md`): the Reviewer runs them independently with fresh evidence
(screenshots, not the Designer's word). If only one agent is available, it
designs only and reports — it does not review and approve its own work,
and the report says so in its first line (`single-context` run). A skipped
deterministic scan is a failed critique run unless the target is native,
where the design review alone is the complete method and carries no
penalty — say so in the report header.

## Done criteria (every command)

- The command's named job is finished, or the exact blocker is named.
- What changed is listed per the command's scope — nothing outside scope
  was touched.
- The Design Gate (`references/design-gate.md`) still decides ship; no
  command passes its own work.
- Report: command run · what changed · gate verdict · what is still open.

## Provenance

Distilled in own words from the impeccable skill (Apache-2.0,
pbakaus/impeccable): `SKILL.md` (commands table, modes, routing),
`reference/critique.md`, `reference/audit.md`, `reference/polish.md`,
`reference/bolder.md`, `reference/quieter.md`, `reference/distill.md`,
`reference/harden.md`, `reference/onboard.md`, `reference/animate.md`,
`reference/colorize.md`, `reference/typeset.md`, `reference/layout.md`,
`reference/delight.md`, `reference/overdrive.md`, `reference/clarify.md`,
`reference/adapt.md`, `reference/optimize.md`, `reference/live.md`,
`reference/generate.md`, `reference/shape.md`, `reference/init.md`,
`reference/document.md`, `reference/extract.md`, `reference/new-work.md`,
`reference/operate.md`, `reference/mode-persuade.md`,
`reference/mode-operate.md`, `reference/mode-read.md`. No playbook text
was copied; each command is a one-paragraph method plus its route into
this skill.
