# Library Selection

Choose by diagnosed problem, not by popularity. Install the smallest set that solves the problem. One core motion plus one supporting effect per viewport is the limit.

Prefer dependencies the project already has. Do not add a library for what native CSS or an existing dependency does well. Before adding one, check license, bundle cost, maintenance, and stack compatibility. Review copied-in source and keep license notices.

Commands and APIs change between versions. Confirm them against the current README or documentation before writing code.

## Liquid Glass React

- Repository: https://github.com/rdev/liquid-glass-react
- Install: `npm install liquid-glass-react`
- Solves: Apple-style liquid glass surfaces with edge refraction, chromatic aberration, frost, and elastic press.
- Key props: `displacementScale` for refraction strength, `blurAmount` for frost, `saturation`, `aberrationIntensity`, `elasticity`, `cornerRadius`, `padding`, `mouseContainer` for tracking a larger area, `overLight` for light backgrounds, and `mode` (`standard`, `polar`, `prominent`, `shader`). The shader mode is the most accurate and the least stable.
- Use for: a few key surfaces such as floating navigation, a primary button, or a hero card, over content worth refracting.
- Avoid for: full-page coverage, long text containers, and performance-sensitive low-end targets. Safari and Firefox only partially support the effect and displacement may not render, so the static fallback must still look finished.
- Rule: specify the reference component and numeric props instead of asking for generic glassmorphism.

## Motion

- Repository: https://github.com/motiondivision/motion
- Documentation: https://motion.dev
- Install: `npm install motion` for React and JavaScript, `motion-v` for Vue. Import React from `motion/react`.
- Solves: declarative animation with springs, layout transitions, shared elements, enter and exit presence, gestures, scroll-linked effects, and timelines.
- Use for: layout jumps, list insertion and removal, panel resizing, sliding tab indicators, cards expanding into detail views, and page transitions. This is the foundation several other libraries build on.
- Avoid for: a simple hover color change that one CSS transition covers.
- Rule: write declarative `animate`, `layout`, and spring transitions. Do not hand-write position interpolation. Check current API documentation instead of relying on memory of older package names.

## NumberFlow

- Repository: https://github.com/barvian/number-flow
- Documentation: https://number-flow.barvian.me
- Supports React, Vue, Svelte, and plain TypeScript or JavaScript, with no dependencies.
- Solves: digits that roll like a counter when a value changes, with prefixes, suffixes, and percent signs staying aligned. Changing the value transitions automatically.
- Key rules: format, locale, prefix, and suffix go through Intl options. Transform, spin, and opacity timings can be tuned separately. `trend` controls digit direction. Reduced motion is respected by default. Group adjacent instances to synchronize layout.
- Known limits: no scientific notation, and no non-Latin digit or RTL locale support yet.
- Use for: dashboard metrics, progress percentages, amounts, counters, and scores that change.
- Avoid for: static numbers, tick-by-tick market data, and hundreds of simultaneously rolling numbers in a table.
- Rule: replace hard-jumping numbers with the component instead of writing rolling math, and keep tabular alignment.

## dnd kit

- Repository: https://github.com/clauderic/dnd-kit
- Documentation: https://dndkit.com
- Framework-agnostic core with adapters for React, Vue, Svelte, Solid, and vanilla JavaScript. Sorting lives in `@dnd-kit/dom/sortable`.
- Solves: drag sorting and drag and drop where neighbors make room during the drag and settle naturally on drop. Pointer, mouse, touch, and keyboard sensors are built in, with ARIA attributes and screen-reader announcements.
- Use for: sortable lists, boards, cross-container drag and drop, grid reordering, nested containers, and virtualized lists.
- Avoid for: plain selection or swipe-to-dismiss, which gestures and state transitions solve without a drag framework.
- Rule: model draggable, droppable, and sortable explicitly and let the library own collision and reflow. Hand-written drag almost always fails on touch or keyboard.

## Animate UI

- Repository: https://github.com/imskyleen/animate-ui
- Skill: https://github.com/imskyleen/animate-ui/blob/main/skills/animate-ui/SKILL.md
- Solves: motion for existing component primitives. `@animate-ui/react` re-exports Radix UI, Base UI, and React Aria primitives with identical APIs and Motion inside, so swapping the import is the change. `@animate-ui/vue` does the same for reka-ui. For shadcn/ui projects, the `@animate-ui/cli` codemod swaps primitive imports and removes CSS animation classes that Motion replaces.
- Method worth reusing: choose the path first (CLI, import swap, or hand-written rules), pass the frequency gate, take every value from motion tokens, enter and exit with ease-out, press at about 0.97 scale, grow overlays from their trigger, exit faster along the entrance path, ship reduced motion with the animation, and verify mid-animation frames plus double-trigger retargeting.
- Use for: shadcn/ui, Radix UI, Base UI, React Aria, or shadcn-vue projects whose dialogs, menus, switches, and tabs feel stiff or static.
- Avoid for: projects without those primitives that only need a background effect. Do not migrate a hand-built overlay onto a primitive library just to animate it, because that changes focus, modality, and dismissal semantics.
- Rule: animate at the primitive layer so one change benefits the whole interface. Never stack CSS enter and exit classes on top of Motion.

## React Bits

- Repository: https://github.com/DavidHDev/react-bits
- Skill: https://github.com/DavidHDev/react-bits/blob/main/skills/react-bits/SKILL.md
- Site: https://reactbits.dev
- Solves: display motion components including headline text entrances, slow animated backgrounds, spotlight cards, galleries, loaders, and controls.
- Method worth reusing: read the project code and design tokens first and preserve local edits. Choose by what the visitor can do, not by effect name. Establish the still frame first, give motion one job per region, and keep the hierarchy intact with all effects stopped. Keep backgrounds inside their section, shade behind text, bind feedback to real events, and test interruption, keyboard, touch, slow operations, and failure.
- Use for: landing pages, portfolios, product showcases, and headline or background moments that need to be memorable.
- Avoid for: high-frequency internal tools and data-dense admin screens. Confirm the component exists in the free registry and inspect its files, props, and dependencies before installing. Never invent a component or API.
- Rule: display effects serve the subject. The visitor should remember the product or result, not the background animation.

## Magic UI

- Repository: https://github.com/magicuidesign/magicui
- Skill: https://github.com/magicuidesign/magicui/blob/main/skills/magic-ui/SKILL.md
- Documentation: https://magicui.design/docs
- Catalog: https://magicui.design/llms.txt
- Solves: ready micro-interactions and section components such as copy buttons, progress bars, marquees, blur-fade entrances, shiny buttons, and animated grid backgrounds, copied into the project through the shadcn registry as `@magicui/*`.
- Method worth reusing: define the outcome and motion intensity first, and do not stack several high-motion effects in one viewport. Confirm the React or Next.js plus Tailwind prerequisites, initialize shadcn, configure the registry, preview with view or dry-run, review the diff after installing, keep component APIs intact, and validate accessibility, responsiveness, performance, and maintainability. Start with one core component plus one supporting effect.
- Use for: ready micro-interactions, social-proof marquees, call-to-action emphasis, and ambient backgrounds.
- Avoid for: non-React or non-Tailwind stacks, and effects whose customization cost exceeds writing the component directly.
- Rule: registry code copied into a project becomes project code. Review it, maintain it, and do not install a pile of components just to delete most of them.

## Bézier Easing

- Repository: https://github.com/gre/bezier-easing
- Solves: cubic-bezier easing as a JavaScript function, defined by two control points and equivalent to the CSS transition timing function.
- Use for: JavaScript-driven animation that must share a curve with CSS tokens, tunable curve parameters, and generating token values in bulk.
- Avoid for: anything CSS can express directly with `cubic-bezier(...)`.
- Rule: rhythm problems are solved with numbers. Put curves in the token table and tune control points with preview comparison.

## Problem lookup

- Neighbors jump when a panel resizes, lists flash on insert or remove, tab indicators teleport: Motion layout and springs.
- shadcn or Radix dialogs, menus, and switches have no motion or cheap motion: Animate UI primitives.
- Numbers and percentages jump, progress digits misalign: NumberFlow.
- Dragged cards do not make room and drops feel abrupt: dnd kit sortable.
- Copy buttons give no feedback, progress bars are inert, a marquee or shiny call to action is needed: Magic UI.
- Headline entrance is flat, hero background is dead, cards lack focus: React Bits, on display pages only.
- Glass cards are merely translucent with no refraction or elasticity: Liquid Glass React, sparingly, with a fallback.
- Rhythm feels wrong but nobody can say why: return to the token table and tune cubic-bezier control points, sharing the curve with JavaScript through Bézier Easing when needed.
- Hover color, focus ring, or a simple fade: native CSS with tokens. No library.
