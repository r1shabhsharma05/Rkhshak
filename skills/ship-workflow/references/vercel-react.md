# Vercel React — performance rules, composition patterns, React Native

Distilled in our own words from vercel-react-best-practices (MIT, 70 rules in 8 categories), vercel-composition-patterns (MIT), and vercel-react-native-skills (MIT). Full rules with wrong/right code examples live in those sources — read the individual rule file before applying a rule, never apply from the one-line summary alone.

## How to use this ref
- Apply by priority: waterfalls first (CRITICAL), then bundle, then server, then client fetching, then re-renders, then rendering, then JS micro-optimisation, then advanced patterns.
- A rule is a check, not a rewrite order: when reviewing, list every violated rule with file:line; when writing, the top two categories decide most of the performance.
- Framework version matters: React 19 rules are React 19+ only — skip them on React 18 and earlier.

## 1. Eliminating waterfalls (CRITICAL)
- Check cheap sync conditions before awaiting flags or remote values.
- Defer `await` into the branch that actually uses the value; start promises early, await late (API routes especially).
- Independent operations run in parallel (`Promise.all`); partially-dependent ones parallelise the independent part.
- Stream with Suspense boundaries instead of blocking the whole page on the slowest fetch.

## 2. Bundle size (CRITICAL)
- Import directly from the module, never through barrel files.
- Prefer statically analysable import and file-system paths — dynamic paths force broad bundles and traces.
- `next/dynamic` for heavy components; load a module only when its feature activates.
- Analytics/logging and other non-critical third-party code load after hydration.
- Preload on hover/focus for perceived speed — only where the intent signal is real.

## 3. Server-side performance (HIGH)
- Authenticate server actions exactly like API routes.
- `React.cache()` for per-request dedup; an LRU cache for cross-request caching.
- No module-level mutable request state in server components — it leaks across requests.
- Hoist static I/O (fonts, logos) to module level; minimise what crosses the server→client boundary (no duplicate serialisation in props).
- Parallelise fetches by restructuring components; chain nested per-item fetches in `Promise.all`.
- `after()` for non-blocking work after the response.

## 4. Client-side data fetching (MEDIUM-HIGH)
- SWR (or equivalent) for automatic request dedup.
- Deduplicate global event listeners; use passive listeners for scroll.
- Version localStorage data and keep it minimal.

## 5. Re-render optimisation (MEDIUM)
- Derive state during render, never in effects; subscribe to derived booleans, not raw values.
- Don't subscribe to state that is only used inside callbacks — defer the read to the usage point.
- Memoise only expensive work; never memo a simple primitive expression; hoist default non-primitive props to constants.
- Primitive values in effect dependencies; split hooks with independent dependencies; functional `setState` for stable callbacks.
- Lazy `useState` initialiser for expensive values; `useRef` for transient frequently-changing values.
- `startTransition` for non-urgent updates; `useDeferredValue` to keep input responsive during expensive renders.
- Never define a component inside a component; put interaction logic in event handlers, not effects.

## 6. Rendering performance (MEDIUM)
- Animate a `div` wrapper, not the SVG element; reduce SVG coordinate precision.
- `content-visibility` for long lists; hoist static JSX outside components.
- Hydration: inline script for client-only data (no flicker), `suppressHydrationWarning` only where the mismatch is genuinely expected.
- `Activity` for show/hide that preserves state; ternary over `&&` for conditionals (falsy values render `0`).
- `useTransition` over manual loading-state flags; React DOM resource hints for preloading; `defer`/`async` on script tags.

## 7. JavaScript performance (LOW-MEDIUM)
- Batch DOM reads/writes (no interleaved layout thrash); group CSS changes via classes or `cssText`.
- Build index Maps for repeated lookups; `Set`/`Map` for O(1) membership; cache property access in loops; cache repeated function results in a module-level Map; cache storage-API reads.
- Combine multiple filter/map passes into one loop; `flatMap` to map+filter in one pass; check array length before an expensive comparison; early-return from functions; hoist RegExp creation out of loops; loop for min/max instead of sorting; `toSorted()` for immutability; `requestIdleCallback` for non-critical work.

## 8. Advanced patterns (LOW)
- Never put a `useEffectEvent` result in effect dependencies.
- Initialise the app once per load, not per mount; store event handlers in refs (`useLatest` style) for stable callback refs.

## Composition patterns — structure that scales
Priority order: component architecture (HIGH) → state management → implementation patterns → React 19 APIs.

### Architecture (HIGH)
- **No boolean-prop proliferation.** Each boolean doubles the state space and grows unmaintainable conditionals. A component with `isThread`, `isEditing`, `isDMThread`… is a rewrite candidate, not a prop list.
- **Compound components.** Structure a complex component as a set of pieces sharing one context (`Frame`, `Header`, `Input`, `Footer`, `Submit`…); the consumer composes exactly the pieces it needs. No hidden conditionals, no prop drilling.

### State management (MEDIUM)
- **The provider is the only place that knows how state is managed.** UI consumes the context interface — it never knows whether state comes from `useState`, a store, or server sync.
- **Generic context interface for dependency injection:** every component context is `{ state, actions, meta }`. Any provider implementing that contract can drive the same UI — swap the provider, keep the UI. Components outside the visual frame but inside the provider can still read state and call actions.
- **Lift state into providers.** State trapped inside a component cannot be reached by siblings (a dialog button that must submit, a preview that must read the draft). Lifting it to a provider fixes that without prop drilling, effect syncing, or ref reads.

### Implementation patterns (MEDIUM)
- **Explicit variants over boolean modes.** `<ThreadComposer channelId="abc" />` says what it renders; a component with five mode flags does not. Each variant composes the pieces it needs and documents itself.
- **Children over render props** for composing static structure — more readable, no callback signatures to learn. Render props stay appropriate when the parent must pass data back to the child (e.g. list `renderItem`).

### React 19 APIs (MEDIUM, React 19+ only)
- No `forwardRef` — `ref` is a regular prop. Use `use()` instead of `useContext()`; `use()` may be called conditionally, `useContext()` may not.

## React Native / Expo
Priority: list performance (CRITICAL) → animation, navigation, UI patterns (HIGH) → state, rendering, monorepo (MEDIUM) → config (LOW).

### Lists (CRITICAL)
- Virtualise any list (FlashList or equivalent) — never render every row.
- Memoise list items; pass primitives so memoisation works; keep stable object references; stabilise callbacks; hoist callbacks and functions out of render.
- No inline style objects in `renderItem`; keep items lightweight — move expensive work out of the item; use compressed images in lists; use item types for heterogeneous lists.

### Animation (HIGH)
- Animate only transform and opacity (GPU properties), never layout properties.
- Prefer `useDerivedValue` over `useAnimatedReaction` for computed animations; `GestureDetector` with `Gesture.Tap` for animated press states instead of `Pressable`.
- Never track scroll position in `useState` — it re-renders on every frame.

### Navigation, UI (HIGH)
- Native stack and native tabs over JS navigators.
- `expo-image` for all images; Galeria for image galleries/lightboxes; `Pressable` over `TouchableOpacity`; native context menus; native modals over JS bottom sheets.
- Handle safe areas in ScrollViews (`contentInset`, `contentInsetAdjustmentBehavior`); measure with `onLayout`, never `measure()`; `StyleSheet.create` or Nativewind for styling.

### State, rendering, monorepo, config (MEDIUM–LOW)
- Minimise state subscriptions and derive values; dispatcher pattern for callbacks; show a fallback on first render instead of a wrong initial state; functional updaters when new state depends on current state; state must represent ground truth.
- React Compiler: destructure functions early in render; use `.get()`/`.set()` for Reanimated shared values, not `.value`.
- Wrap strings in `Text` components; never `&&` with a potentially falsy value for conditional rendering.
- Native dependencies live in the app package (monorepo); single dependency versions across packages; import from the design-system folder; hoist `Intl` formatter creation; load fonts natively at build time via config plugins.

## Done criteria
- Review: every violated rule listed with file:line, grouped by priority, with the fix named — not a vague "optimise this".
- Refactor: the top-priority violation is fixed first and verified by measurement (render count, bundle output, or trace), not by reading the diff.
- Composition change: no new boolean prop added; a component that gained a third boolean mode is split into explicit variants instead.

## Honest limits
- These are one-line distillations: the source rule files carry the wrong/right examples and the edge cases — read the rule before applying it.
- Rules assume the framework versions they were written against; a rule that contradicts the installed version's docs loses to the docs.
- Micro-optimisations (category 7) are last — applying them before fixing waterfalls or bundle size is wasted motion.

## Provenance
Distilled in our own words from vercel-react-best-practices (MIT, 70 rules), vercel-composition-patterns (MIT), and vercel-react-native-skills (MIT). Full rules with wrong/right code examples live in those sources.
