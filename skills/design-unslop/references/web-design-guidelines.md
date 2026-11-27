# Web Interface Guidelines — UI review checklist

Distilled in our own words from the Web Interface Guidelines (upstream `vercel-labs/web-interface-guidelines`, fetched live from its command source). The upstream source is the authority when this ref and the live guidelines disagree — fetch fresh before a review when the guidelines may have changed. Use when asked to review a UI, check accessibility, audit design, or check a site against best practices. Run it as part of the design gate (`references/design-gate.md`), never as a substitute for it.

## How to run a review
1. Take the files or pattern given (or ask which files to review — never guess the scope).
2. Read the files, check them against every section below.
3. Output findings grouped by file, in `file:line` format, terse — state the issue and the location, skip explanation unless the fix is non-obvious. No preamble. A file with no findings gets a `✓ pass` line.

## Accessibility
- Icon-only buttons need `aria-label`; form controls need a `<label>` or `aria-label`; decorative icons need `aria-hidden="true"`.
- Interactive elements need keyboard handlers (`onKeyDown`/`onKeyUp`); use `<button>` for actions and `<a>`/`<Link>` for navigation, never a `<div onClick>`.
- Images need `alt` (or `alt=""` when decorative); meaningful media needs captions, transcripts, or descriptions; media controls need keyboard support and decorative media needs hiding from assistive tech.
- Use semantic HTML (`<button>`, `<a>`, `<label>`, `<table>`) before reaching for ARIA.
- Headings hierarchical `<h1>`–`<h6>`; include a skip link for main content; `scroll-margin-top` on heading anchors.
- Async updates (toasts, validation) need `aria-live="polite"`.

## Focus states
- Interactive elements need a visible focus state (`focus-visible:ring-*` or equivalent). Never `outline: none` without a focus replacement.
- Prefer `:focus-visible` over `:focus` (no ring on click); group focus with `:focus-within` for compound controls.
- Sticky headers, footers, and overlays must not cover the focused element.

## Forms
- Inputs need `autocomplete` and a meaningful `name`; correct `type` (`email`, `tel`, `url`, `number`) and `inputmode`.
- Never block paste (`onPaste` + `preventDefault`); labels clickable (`htmlFor` or wrapping the control); disable spellcheck on emails, codes, usernames.
- Checkbox/radio label + control share a single hit target (no dead zones).
- Submit stays enabled until the request starts, spinner during the request; errors inline next to fields, focus the first error on submit.
- Placeholders end with `…` and show an example pattern; `autocomplete="off"` on non-auth fields to avoid password-manager triggers.
- Warn before navigation with unsaved changes (`beforeunload` or a router guard).

## Animation
- Honor `prefers-reduced-motion` (reduced variant or disable); muted decorative loops must stop under it; autoplay motion over 5 seconds alongside other content needs pause/stop/hide controls.
- Animate `transform`/`opacity` only; never `transition: all` — list properties explicitly; set the correct `transform-origin`.
- SVG: transforms on a `<g>` wrapper with `transform-box: fill-box; transform-origin: center`.
- Animations must be interruptible — they respond to user input mid-animation.

## Typography
- `…` not `...`; curly quotes `“` `”` not straight `"`; non-breaking spaces in `10&nbsp;MB`, `⌘&nbsp;K`, brand names.
- Loading states end with `…` (`"Loading…"`, `"Saving…"`).
- `font-variant-numeric: tabular-nums` for number columns and comparisons; `text-wrap: balance` or `text-pretty` on headings (no widows).

## Content handling
- Text containers handle long content: `truncate`, `line-clamp-*`, or `break-words`; flex children need `min-w-0` to allow truncation.
- Handle empty states — never render broken UI for empty strings or arrays; user-generated content must survive short, average, and very long inputs.

## Images
- `<img>` needs explicit `width` and `height` (prevents layout shift); below-fold images `loading="lazy"`; above-fold critical images `priority` or `fetchpriority="high"`.

## Performance
- Large lists (>50 items): virtualise (`virtua`, `content-visibility: auto`).
- No layout reads in render (`getBoundingClientRect`, `offsetHeight`, `scrollTop`…); batch DOM reads/writes, never interleave them.
- Prefer uncontrolled inputs; controlled inputs must be cheap per keystroke.
- `<link rel="preconnect">` for CDN/asset domains; critical fonts preloaded with `font-display: swap`.
- Prefer `<video autoplay muted loop playsinline>` over an animated GIF, with a still alternative; short non-essential loops: Safari H.264 MP4 `<picture>` source, `prefers-reduced-motion` media condition, still fallback.

## Navigation & state
- The URL reflects state — filters, tabs, pagination, expanded panels in query params; deep-link all stateful UI (if it uses `useState`, consider URL sync).
- Links use `<a>`/`<Link>` (Cmd/Ctrl-click and middle-click support).
- Destructive actions need a confirmation modal or an undo window — never immediate.

## Touch & interaction
- `touch-action: manipulation` (no double-tap zoom delay); `-webkit-tap-highlight-color` set intentionally; `overscroll-behavior: contain` in modals/drawers/sheets.
- Page rubber-band suppression: `overscroll-behavior: none` on `<html>` inside `@media (pointer: fine)`; keep coarse-pointer defaults for pull-to-refresh. Test hybrid touch devices — `pointer` describes the primary input, and `none` also disables scroll chaining and native swipe navigation.
- During drag: disable text selection, `inert` on dragged elements; drag/swipe/pinch/path gestures need tap/click and keyboard alternatives unless essential.
- `autoFocus` sparingly — desktop only, single primary input, never on mobile.

## Safe areas & layout
- Full-bleed layouts need `env(safe-area-inset-*)` for notches.
- Avoid unwanted scrollbars: `overflow-x-hidden` on containers, fix the content overflow rather than hiding it. Flex/grid over JS measurement for layout.

## Dark mode & theming
- `color-scheme: dark` on `<html>` for dark themes (fixes scrollbars and inputs); `<meta name="theme-color">` matches the page background.
- Native `<select>`: explicit `background-color` and `color` (Windows dark mode).

## Locale & i18n
- Dates/times via `Intl.DateTimeFormat`, numbers/currency via `Intl.NumberFormat` — never hardcoded formats.
- Detect language via `Accept-Language` / `navigator.languages`, not IP.
- Brand names, code tokens, identifiers: wrap with `translate="no"`.

## Hydration safety
- Inputs with `value` need `onChange` (or use `defaultValue` for uncontrolled).
- Date/time rendering: guard against hydration mismatch (server vs client); `suppressHydrationWarning` only where truly needed.

## Hover & interactive states
- Buttons/links need a `hover:` state (visual feedback); interactive states increase contrast — hover/active/focus more prominent than rest.

## Content & copy
- Active voice: "Install the CLI", not "The CLI will be installed". Second person; avoid first person.
- Title Case for headings/buttons (Chicago style); numerals for counts ("8 deployments", not "eight"); specific button labels ("Save API Key", not "Continue").
- Error messages include the fix or next step, not just the problem; `&` over "and" where space-constrained.

## Anti-patterns — flag every one
`user-scalable=no` or `maximum-scale=1` disabling zoom · `onPaste` with `preventDefault` · `transition: all` · `outline-none` without a focus-visible replacement · inline `onClick` navigation without `<a>` · `<div>`/`<span>` with click handlers (should be `<button>`) · images without dimensions · large arrays `.map()` without virtualization · form inputs without labels · icon buttons without `aria-label` · hardcoded date/number formats · `autoFocus` without justification · animated GIF where compressed video fits · gesture-only action without tap/click and keyboard alternative.

## Output format
```text
## src/Button.tsx

src/Button.tsx:42 - icon button missing aria-label
src/Button.tsx:18 - input lacks label
src/Button.tsx:55 - animation missing prefers-reduced-motion
src/Button.tsx:67 - transition: all → list properties

## src/Modal.tsx

src/Modal.tsx:12 - missing overscroll-behavior: contain
src/Modal.tsx:34 - "..." → "…"

## src/Card.tsx

✓ pass
```

## Honest limits
- This is a code-review checklist, not a design judgement: it catches violations, it does not say whether the design is good. The design gate and the art-direction pass decide that.
- The upstream guidelines change; fetch fresh before a review when currency matters.
- Some rules need a live browser to verify (focus visibility, touch behaviour, layout shift) — static review flags the suspect, it does not prove the failure.

## Provenance
Distilled in our own words from the Web Interface Guidelines (upstream `vercel-labs/web-interface-guidelines` command source, fetched live). Full rules and output format live in that source.
