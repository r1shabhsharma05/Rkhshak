# Slop Detector — the systematic manual scan

A checkable list of the rules that make a screen read as generated, distilled
in own words from the documented rules of the impeccable skill (Apache-2.0):
its craft floor (verify + refuse lists), its technical audit dimensions, and
its hook's per-edit tier. Run it on the **rendered screen at the sizes it
ships at**, never on code alone. It sits on top of
`references/vibe-code-tells.md` (the tells) and
`references/design-self-review.md` (the 10-minute self-review) — it does not
replace either. The Reviewer runs it independently; the Designer never scores
its own screen.

## What this is not (honest limit)

The source skill ships a 62-rule automated detector inside a compiled engine
binary. That binary is **not** part of this skill, is never installed or
invoked by it, and its full rule list is not reproduced here — it is not
readable as text. This file is the **documented, human-checkable subset**:
**42 rules** (23 verify + 19 refuse), each checkable by eye on a render.
A clean run here means "no documented rule fired", not "a machine proved
it clean". Layout taste, copy cadence, and palette judgment still need the
self-review and a fresh pair of eyes.

## How to run it

1. Render the screen at every ship size (desktop + phone at minimum). One
   batched look per size — fix what one look shows before looking again.
2. Walk every rule below. Mark each **PASS / FAIL / N-A** (N-A only with a
   one-line reason, e.g. "no dark mode exists"). Record where each FAIL lives
   (component + what you saw).
3. Check the **immediate tier first** (below): broken images, overflowing
   content, contrast/legibility failures, gradient text, glow shadows,
   design-system drift. Any FAIL there stops the pass — fix it before
   walking the rest.
4. Score every FAIL with a severity (P0 blocking, P1 major, P2 minor,
   P3 polish — see `references/polish-playbooks.md`). If unsure between two
   levels, ask: would a user contact support about this? Yes means at least P1.
5. Feed the FAILs into the Design Gate (`references/design-gate.md`).
   The gate, not this list, decides ship.

## A. Verify — 23 mechanical checks (each is a check on the built result)

| # | Check | Fail means |
|---|---|---|
| A1 | Body and placeholder text contrast ≥ 4.5:1, large text ≥ 3:1. On coloured surfaces, tint secondary text from that hue or the foreground — never grey. | Text that fails the ratio, or grey secondary text on colour |
| A2 | Shadows carry an offset and a soft blur. A zero-offset coloured halo is decoration. | Halo/glow shadow with no offset |
| A3 | Spacing: tight groups, generous separation, more space above a heading than below it. Read the computed values, not the intent. | Even spacing everywhere, or a heading hugging the text above it |
| A4 | Body measure 65–75ch, display type max 6rem, tracking floor −0.04em, balanced headings, obvious scale and weight steps. | Measure outside the range, or sizes/weights that blur together |
| A5 | Real copy at every breakpoint — nothing overflows, clips, or collides. | Overflow or collision at any ship size |
| A6 | Motion: one authored moment, not scattered effects and not one identical entrance on every section. | Repeated section reveals, pulses, shimmers, breathing glows |
| A7 | Motion uses exponential ease-out from an already-visible default. Blur, backdrop-filter, clip-path, mask, and shadow are allowed only while they stay smooth. | Motion that starts hidden, linear easing, or janky filter animation |
| A8 | States designed: hover, disabled, loading, error, empty — for every component on the screen. | Any state missing or unhandled |
| A9 | Browser surfaces carry the design: text selection, caret, scrollbars, focus rings, underline offset, tabular numerals. | Any of these left on browser defaults |
| A10 | Copy is the product's own language. Controls name their action; errors name the problem and the recovery. | Generic labels, or errors that name neither problem nor fix |
| A11 | Coverage: every brief requirement is present and findable within seconds. | A requirement missing, buried, or unreachable |
| A12 | Interactive elements have proper ARIA roles, labels, and states. | An interactive element with no role, label, or state |
| A13 | Keyboard: visible focus indicator, logical tab order, no traps. | Focus invisible, order illogical, or a trap |
| A14 | Semantic HTML: heading hierarchy, landmarks, real buttons — not divs acting as buttons. | Div-as-button, skipped heading level, missing landmark |
| A15 | Images carry alt text that describes them accurately. | Missing, empty-on-meaningful, or wrong alt text |
| A16 | Forms: every input labelled, errors messaged clearly, required indicators present. | Unlabelled input, cryptic error, missing required marker |
| A17 | Reduced motion: an intentional alternative that preserves state change and hierarchy. No global `0.01ms` kill, no flashing above threshold, no motion that blocks focus, reading, or a task. | Motion removed wholesale, or flashing/blocking motion |
| A18 | Performance: no layout-property animation, no unbounded blur/filter/shadow, no layout read/write in loops. | Jank, dropped frames, or layout thrash |
| A19 | Images lazy-loaded, assets optimised, no unused imports or dependencies. | Unoptimised assets or dead imports shipped |
| A20 | Theming: colours through tokens only, no hard-coded values; dark-mode variants work with correct contrast. | A hard-coded colour, or dark mode broken/low-contrast |
| A21 | Responsive: no fixed widths that break mobile; touch targets ≥ 24px (44px preferred); no two undersized targets overlapping. | Horizontal scroll, clipped layout, or tiny/overlapping targets |
| A22 | Touch gestures work: drag surfaces and scrollable strips respond to touch, do not swallow page scroll, and clear their state on cancel/interrupt. | A gesture that fails, sticks, or hijacks scroll under touch |
| A23 | Claims and configuration come from supplied truth; illustrative values are labelled as illustrative. | An invented number, claim, or config presented as real |

## B. Refuse — 19 defaults (the brief's own words can earn one back, except B3)

These are the category's defaults, not bans — except B3, which is a ban.
Reaching for one when the axis is free means the choice was not decided;
rewrite the element, do not soften it. A pinned brief or the committed
visual world overrides any of these except B3.

| # | Default to refuse | Why it reads as slop |
|---|---|---|
| B1 | Same-size cards of icon + heading + text as the page structure. Nested cards are always wrong. | Cards are the lazy container |
| B2 | The hero-metric template: big number, small label, supporting stats, accent. | The most-copied hero in the category |
| B3 | **BAN — no brief earns it back.** A kicker or eyebrow above a heading. | The heading carries its own weight |
| B4 | Section numbers (01 / 02 / 03) unless the sequence itself carries information the reader needs. | Numbering as decoration |
| B5 | A modal for a task that needs neither interruption nor protected focus. | Interruption without a reason |
| B6 | Gradient text. Emphasis comes from weight or size. | The cheapest emphasis |
| B7 | Glass and blur as decoration rather than as a specific effect. | Frosting with no job |
| B8 | A bar down one side of a rounded box (one-sided border, inset shadow, pseudo-element). Use a full border, a tint, or a leading icon/label. | The one-sided accent bar |
| B9 | Hard offset shadows (`4px 4px 0`) outside a world that is actually neobrutalist. | A costume, not a depth system |
| B10 | Sparklines, progress rings, and soft-shadowed rounded rectangles standing in for content. | Charts as wallpaper |
| B11 | Monospace as a costume for "technical" rather than for code, data, or measurement. | Type cosplaying as engineering |
| B12 | A system display face (Impact, Arial Black, the platform sans) as the display voice. Source and self-host a face whose character matches the approved lettering. | The closest installed font is a failure, not a fallback |
| B13 | Unicode glyphs or emoji standing in for an icon system. Icons are drawn, from a real library or authored SVG, in one consistent stroke and weight. | Glyphs pretending to be icons |
| B14 | Geometric masks standing in for organic contours (circle/polygon/radial-gradient cutout approximating a photographic edge). Derive an alpha matte from the actual image, or omit the cutout. | The cheap version of the effect |
| B15 | Light or dark picked by category. Pick it from the use scene: who, where, under what ambient light. | Theme as a category default |
| B16 | Elevation declared twice (a 1px border under a wide soft shadow is the ghost card). Declare border **or** shadow, once. Card radii stay 12–16px; pills are for small controls. | Double-declared elevation |
| B17 | Sketch-style SVG scenes, `doodle` class names, `feTurbulence` grain as illustration. Real illustration or none. (Crisp vector shapes, diagrams, animated linework, and shader effects stay first-class — this bans SVG imitating pictures, never SVG doing geometry.) | Amateur illustration cosplay |
| B18 | `repeating-linear-gradient` stripes and two-axis grid overlays without an actual canvas, map, blueprint, or measuring tool underneath. | Texture with no subject |
| B19 | Tracking below −0.04em. −0.02 to −0.03em usually reads better. | Crushed letter-spacing |

## Immediate tier — check first, interrupt the pass

Six findings are worth stopping an edit for, because each is mechanical and
unambiguous: **broken images · overflowing content · contrast/legibility
failures · gradient text · glow shadows · design-system drift** (a token,
component, or value used that the system does not define). Fix any of these
before walking sections A and B. Everything else — copy cadence, palette
and typography taste, layout rhythm — belongs to the full pass, not the
interruption.

## Done criteria

- Every rule A1–A23 and B1–B19 marked PASS, FAIL, or N-A with a reason.
- Zero P0 FAILs open. Every P1 has a fix route named in the gate report.
- Every FAIL names the component and what was seen — no bare rule numbers.
- A finding the brief or the committed world sanctions is recorded as such
  with the evidence (whose decision, what it says), not silently dropped.
- The run is re-done after fixes; the new run's FAIL list is compared
  against the old one (`references/design-regression.md`) — a regression
  is Critical-priority.

## Honest limits

- This list cannot judge layout, taste, or whether a screen feels authored
  for its product — that is the critique in
  `references/polish-playbooks.md` and the self-review.
- A PASS here is not a machine verdict. The automated detector, its live
  browser overlay, its hook, and its variant mode are engine tooling and
  are **never** installed or run by this skill without the owner's word.
- Native screens (iOS/Android): the web-markup checks do not apply; run
  the design review only and say so in the report.

## Provenance

Distilled in own words from the impeccable skill (Apache-2.0,
pbakaus/impeccable): `SKILL.md` (commands table), `reference/craft-floor.md`
(verify + refuse lists), `reference/audit.md` (five technical dimensions),
`reference/hooks.md` (per-edit vs deep-pass tiers). No engine code, binary,
or rule text was copied; the method was rewritten as a manual checklist.
