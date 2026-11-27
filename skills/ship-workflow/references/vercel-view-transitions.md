# Vercel React View Transitions — native-feeling animation without a library

Distilled in our own words from vercel-react-view-transitions (MIT). Full implementation workflow, CSS recipes, patterns, troubleshooting, and Next.js integration live in that source — read its implementation guide step by step when adding transitions to an existing app; start with the audit, do not skip it.

## First principle
Every `<ViewTransition>` must communicate a spatial relationship or continuity. If you cannot articulate what it communicates, do not add it. Animation is not decoration here.

## Implement all applicable patterns, in this order
| Priority | Pattern | Communicates |
|---|---|---|
| 1 | Shared element (`name`) | "Same thing — going deeper" |
| 2 | Suspense reveal | "Data loaded" |
| 3 | List identity (per-item `key`) | "Same items, new arrangement" |
| 4 | State change (`enter`/`exit`) | "Something appeared/disappeared" |
| 5 | Route change (page-level) | "Going to a new place" |

This is an implementation order, not a pick-one list. Implement every pattern that fits the app; skip one only when the app has no use case for it.

## Choosing the animation style
| Context | Animation |
|---|---|
| Hierarchical navigation (list → detail) | Type-keyed `nav-forward` / `nav-back` (directional slide) |
| Lateral navigation (tab-to-tab) | Bare `<ViewTransition>` (fade) or `default="none"` |
| Suspense reveal | `enter`/`exit` string props |
| Revalidation / background refresh | `default="none"` (silent) |

Directional slides are reserved for hierarchical navigation and ordered sequences (prev/next photo, carousel, paginated results) — "next" slides from the right, "previous" from the left. Lateral navigation with a directional slide falsely implies spatial depth.

## Availability
- **Next.js:** do not install `react@canary` — the App Router already bundles the React canary channel; `<ViewTransition>` works out of the box. `npm ls react` may show a stable-looking version; that is expected. Do not add the old `experimental.viewTransition` flag.
- **Without Next.js:** stable `react` and `react-dom` 19.3 or newer (`ViewTransition` and `addTransitionType` became stable in 19.3). Earlier stable versions do not include these APIs.
- Browser support: Chromium 125+, Firefox 144+, Safari 18.2+. Unsupported browsers skip animations gracefully — never gate functionality on transitions.

## Core concepts
- React auto-assigns a unique `view-transition-name` and calls `document.startViewTransition` behind the scenes. **Never call `startViewTransition` yourself.**
- Only `startTransition`, `useDeferredValue`, or `Suspense` activate view transitions. Regular `setState` does not animate. `flushSync` skips animations — use `startTransition`.
- **Placement rule:** `<ViewTransition>` only activates enter/exit if it appears before any DOM nodes. A wrapping `<div>` around it suppresses enter/exit.
- **Triggers:** `enter` (first inserted during a transition), `exit` (first removed), `update` (DOM mutations inside, or the boundary moving because of an immediate sibling), `share` (named VT unmounts and another with the same `name` mounts in the same transition).
- **Props:** `"auto"` (browser cross-fade), `"none"` (disabled), a class name (custom CSS), or a `{ [type]: value }` map for type-specific animations. If `default` is `"none"`, all triggers are off unless explicitly listed.
- **CSS pseudo-elements:** `::view-transition-old(.class)`, `::view-transition-new(.class)`, `::view-transition-group(.class)`, `::view-transition-image-pair(.class)`.

## `default="none"` — deliberate, not default
- Without it, every VT fires the browser cross-fade on **every** transition — Suspense resolves, deferred-value updates, background revalidations. Use `default="none"` on named/shared elements and type-keyed page VTs.
- But it also turns off `update` (layout morphs) and `share` (a named pair with no explicit `share` prop never morphs). Keyed list items and displaced siblings *want* update — leave them bare or set `update="auto"`.

## Transition types
- Tag a transition with `addTransitionType` (call multiple times to stack types) so VTs can pick different animations by context; pass a type map to `enter`, `exit`, and `share`. TypeScript type-keyed objects require a `default` key.
- `router.back()` and browser back/forward carry **no transition types** — type-keyed animations resolve to `default` and do not play; untyped shared-element morphs still apply. For typed animations, use `router.push()` with an explicit URL.
- Types exist during navigation but **not** during subsequent Suspense reveals (separate transitions, no type). Type maps for page-level enter/exit; simple string props for Suspense reveals.
- Extract the type-keyed VT into a reusable wrapper (e.g. `DirectionalTransition`) so every page does not repeat the type map — one place to adjust when types are added.

## Shared elements
- Same `name` on two VTs — one unmounting, one mounting — creates a morph. Names must be globally unique (`photo-${id}`).
- Only one VT with a given `name` may be mounted at a time: if a component with a named VT renders in both a modal/popover and a page, both mount and the morph breaks — make the name conditional via a prop, or move the named VT into the specific consumer.
- `share` takes precedence over `enter`/`exit`. When no pair forms (target page lacks the name), `enter`/`exit` fires instead — decide whether the element needs that fallback animation.
- Two silent failures: (1) `default="none"` with no explicit `share` prop — share resolves to none; (2) type-keyed `share` where the navigation never adds the type — a plain link click resolves the map's `default`. Every link that should morph must add the type (`transitionTypes` on `next/link`, or `addTransitionType`).
- Never use a fade-out exit on pages with shared morphs — use a directional slide instead.
- A shared pair forms only when both views render in the same transition: if incoming content suspends, only its fallback exists for that update. The target must be in the DOM at navigation time — render it above the data boundary or prefetch/cache so it resolves in time.
- **List + shared element are independent concerns.** A list item containing a shared element needs two nested boundaries: outer keyed VT for list identity, inner named VT for the cross-route morph. Missing either layer means that animation silently does not happen.

## Common patterns
- **Enter/exit:** `{show && (<ViewTransition enter="fade-in" exit="fade-out"><Panel /></ViewTransition>)}` — always pair `enter` with `exit`.
- **List reorder:** keyed `<ViewTransition>` per item, triggered inside `startTransition`, no wrapper `<div>` between list and VT.
- **Layout displacement morph:** only content inside an activated boundary animates position — everything else teleports. Wrap sibling content below a growing/shrinking list in a bare `<ViewTransition>` so it glides instead of jumping. (Alternative: pad fixed-size lists to a constant slot count so nothing below moves.)
- **Force re-enter with `key`:** `<ViewTransition key={searchParams.toString()} …>` — caution: wrapping `<Suspense>`, a changing `key` remounts the boundary and refetches.
- **Suspense fallback → content:** cross-fade with a bare VT around `<Suspense>`, or directional reveal with separate VTs on fallback (`exit`) and content (`enter`, `default="none"`). An element in **both** fallback and content flickers — render it outside the `<Suspense>` boundary or pin it with a `view-transition-name`.
- **Nested VT limitation:** when a parent VT mounts/unmounts as one unit with nested VTs inside, the nested ones do not fire their own enter/exit — only the outermost animates. A child VT inside a *persistent* parent fires normally. Per-item staggered animations during page navigation are not currently available in Next.js.
- **Isolate persistent elements:** give headers/navbars/sidebars a real `view-transition-name` (never `none` — that is the CSS default, i.e. no isolation) plus isolation CSS, so they do not slide with page content. Same for floating popovers/menus — name a wrapper you own; naming an interactive element means it is skipped by hit-testing while a transition runs, so portal named popovers.
- **Root cross-fade:** disabling the root animation keeps unnamed regions rendering live during transitions; named/classed groups still animate above it.
- **Timing guide:** direct toggle 100–200ms; route slide 150–250ms; Suspense reveal 200–400ms; shared morph 300–500ms.

## Next.js specifics
- `transitionTypes` prop on `next/link` works in Server Components, no wrapper needed.
- Place directional VTs in **page components, not layouts** — layouts persist across navigations and never trigger enter/exit, and a layout VT wrapping `{children}` silently disables page-level enter/exit. A bare layout VT works only if pages have no VTs of their own.
- Layout-hosted chrome keeps its state across navigations for free — no `Activity` needed there; reserve `Activity` for in-page show/hide that must preserve state while animating.
- Same-route dynamic segments (e.g. `/collection/[slug]`): use the `key` + `name` + `share` pattern.
- Read the installed Next.js version's View Transitions guide before editing — the installed version is authoritative for flags and API signatures.

## Accessibility — mandatory
- Always add the reduced-motion CSS to the global stylesheet: under `prefers-reduced-motion: reduce`, all `::view-transition-*` animations get `0s` duration and delay.
- Keep reveal durations short; the `::view-transition` overlay is fixed and its snapshots do not scroll.

## Troubleshooting (symptom → cause)
- VT not activating: VT must precede any DOM node, and the update must be inside `startTransition`. A raw `viewTransitionName` only isolates — it does not activate.
- "Two ViewTransition components with the same name": names must be globally unique; use IDs.
- Unrelated content crossfades: a bare VT cross-fades on every trigger — set `default="none"` and opt in per trigger.
- Shared morph silently not firing: `share` resolved to `none` (see Shared elements above).
- Shared morph competes with a page fade: remove the exit or use motion that preserves continuity.
- `router.back()` skips the directional slide: traversals carry no types (see Transition types).
- Section below a list teleports: it is outside any activated boundary, its VT has `default="none"` (disables `update`), or it is not an immediate sibling of the changing content.
- Only updates animate (no enter/exit): without `<Suspense>`, React treats swaps as updates — conditionally render the VT itself, or wrap in `<Suspense>`.
- Suspense reveal does not animate: use string props, not a type map (no type in a Suspense transition).
- Skeleton controls slide away: give matching controls the same `viewTransitionName`.
- Backdrop-blur flickers: hide the old snapshot for that element.
- `border-radius` lost: apply it directly to the captured element.

## Done criteria
- Navigation map written first (every route, direction, VT pattern); every row walked and confirmed: pair forms or `enter`/`exit` fallback present, persistent elements static, Suspense reveals independent of directional navigations.
- Reduced-motion CSS present. No animation that the author cannot explain in one sentence about spatial relationship or continuity.

## Honest limits
- Browser support is not universal — unsupported browsers skip animations; functionality must never depend on them.
- Named participants are skipped by hit-testing during a transition (no CSS override); brief dead clicks on named interactive elements are the price of the name.
- Per-item staggered enter during page navigation and layout-level VT + page-level VT coexistence are current upstream limitations, not bugs to work around with hacks.

## Provenance
Distilled in our own words from vercel-react-view-transitions (MIT). Full implementation workflow, CSS recipes, patterns, troubleshooting, and Next.js integration live in that source.
