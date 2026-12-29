---
name: dynamic-ui-polish
description: Analyze an existing page, screenshot, or frontend codebase and polish its dynamic UI in a closed loop of audit, diagnosis, code changes, preview verification, and iteration. Use for enter and exit motion, state transitions, hover and press feedback, loading states, layout continuity, animated numbers, drag sorting, easing, and motion rhythm, while preserving function, content, and visual identity.
---

# Dynamic UI Polish

Polish the dynamic behavior of an existing interface. Do not redesign it from scratch and do not stop at advice. Edit the code, preview the result, verify it, and iterate.

Give the work concrete references, components, numeric tokens, and checks. Translate vague requests such as "more premium" or "smoother" into a component choice, a duration, an easing curve, and a verification step.

## Inputs and invariants

- Accept a frontend project, a running page with screenshots, or a screenshot alone.

- Preserve function, content, information architecture, brand color, and overall style unless the user explicitly asks for a redesign.

- Default to the subtle intensity level and start work. Report the level used. Adjust it when the user asks for calmer, livelier, faster, or slower motion.

- With a screenshot and no code, produce an annotated audit first, then ask for the project or build an agreed runnable prototype. Never claim the original project was changed.

## 1. Establish a baseline

- Read the project before editing. Identify the stack, package manager, dependencies, design tokens, component library, and routing.

- Prefer what the project already has. Reuse its animation library, component primitives, and tokens instead of adding a parallel system.

- Run the bundled static audit for evidence: `python3 scripts/audit_ui.py <project-path>`, with `--json` for machine-readable output. Treat it as a static signal and confirm findings against the real page.

- Capture desktop and mobile screenshots before editing. Record the first viewport hierarchy, primary action, numbers, lists, overlays, and loading states.

- Run type checking or the build before editing and keep the output. Compare after editing to prove no new errors were introduced.

- List what must not change: copy, data, routes, state logic, and visual identity.

## 2. Audit the dynamic experience

- Audit five dimensions per region: layout and hierarchy, component state coverage, interaction feedback, missing or stiff motion, and rhythm consistency.

- Apply the frequency gate before adding motion. High-frequency controls such as press, switch, tabs, menus, and tooltips move quickly and briefly. Occasional surfaces such as dialogs, drawers, selects, and toasts may use their full role rhythm. Rare moments such as success, onboarding, numbers, and headlines may run longer with more elasticity. Keyboard-invoked palettes get the shortest fade and slight scale.

- Name the purpose of every animation: feedback, spatial, state, continuity, or delight. Skip motion with no nameable purpose.

- Fix in this order: press and hover feedback, visible focus, enter and exit, state swaps, layout continuity, loading and completion states, animated numbers, drag, then headline and ambient effects.

- Write findings as an executable list. Each item names the location, the evidence, the component or token to use, and the expected feel.

## 3. Choose libraries and components

- Read `references/library-selection.md` before choosing. Pick the smallest set that solves the diagnosed problems. One core motion plus one supporting effect per viewport is the limit. Never install every library at once.

- Use Motion for layout jumps, panel resizing, list insertion and removal, shared elements, gestures, and springs. Write declarative animation instead of hand-rolled position math.

- Use Animate UI when shadcn/ui, Radix UI, Base UI, React Aria, or shadcn-vue components need motion. Prefer its CLI codemod or import swap so the original API and accessibility semantics stay intact. Do not stack CSS enter and exit classes on top of it.

- Use NumberFlow for changing numbers, percentages, amounts, and counters. Format through Intl options, keep prefixes and suffixes aligned, and group adjacent numbers so they move together.

- Use dnd kit for drag sorting, boards, and cross-container drag and drop. Model draggable, droppable, and sortable explicitly and keep the keyboard path. Do not hand-write pointer collision logic.

- Use React Bits for headline entrances, slow animated backgrounds, spotlight cards, and other display effects on landing and showcase pages. Confirm the component exists in the free registry and check its props and dependencies. Never invent a component name or API.

- Use Magic UI for ready micro-interactions such as copy buttons, progress bars, marquees, and call-to-action emphasis. Preview registry changes with view or dry-run, then review the diff after installing.

- Use Liquid Glass React sparingly on key surfaces that need refraction and elastic press. Ship a static fallback for browsers where displacement is unavailable.

- Express easing numerically. Use CSS cubic-bezier directly when CSS can express the curve. Use Bézier Easing only when JavaScript needs the same curve as a function.

- Do not add a dependency for what native CSS or an existing dependency already does well. Before adding one, check license, bundle cost, maintenance, and stack compatibility, and report what was added and why.

- Review copied-in component source. Confirm dependencies, global CSS, keyframes, and accessibility attributes, and keep license notices.

## 4. Implement with tokens

- Read `references/motion-tokens.md` and set project motion tokens before editing components. One role, one value, across the whole interface.

- Animate transform, opacity, and filter. Do not animate width, height, top, left, or margin. Disclosure height is the exception, and its children must not stretch.

- Enter and exit with ease-out. Move within the screen with ease-in-out. Change color with ease. Never enter with ease-in. Exit along the entrance path, faster.

- Grow anchored overlays from their trigger. Align transform-origin with the trigger and start from a scale of about 0.7 to 0.96 by kind. Centered dialogs grow from the center.

- Give press feedback immediately. Scale buttons to about 0.97 and large cards or rows to about 0.985, with a spring return. Pressable elements do not scale on hover. Hover changes color, background, border, or shadow, and only on hover-capable fine pointers.

- Make state swaps continuous. Copy to copied, play to pause, tab changes, and number changes bridge with a light blur, fade, or slide. Never hard-cut and never scale text.

- Make layout changes continuous. When panels resize or lists reorder, neighbors move smoothly into place and children keep their proportions.

- Bind feedback to real events. Loading, success, failure, empty, and retry states all need a designed response. Never fake progress or completion.

- Treat keyboard, touch, and pointer equally. Focus stays visible, Escape closes overlays, focus returns to the trigger, touch targets are large enough, and drag has a keyboard path.

- Ship reduced-motion support with the animation. Under prefers-reduced-motion, remove translation and scaling and keep fades. Pause loops off screen. Content stays fully usable without motion.

- Keep primary first-viewport text and actions visible before hydration. Entrance motion belongs to decoration and below-the-fold content.

- Keep animated backgrounds inside their section, never fixed to the viewport. Shade behind text so every frame stays readable. With all motion stopped, the hierarchy must still hold.

- Change one region and one variable at a time, then preview. Do not batch unverified changes.

## 5. Verify in preview

- Watch the middle of each animation in a real browser, not only the resting state. Check for elements covering labels, baseline jumps, stretched text, and off-center icons.

- Trigger the same control twice in quick succession. Motion retargets to the new goal instead of restarting. Walk the same path by keyboard.

- Verify desktop and mobile. Check overflow, occlusion, touch feedback, the brightest frame, console errors, and layout shift.

- Verify reduced motion. Elements still appear and disappear, and nothing travels.

- Slow animations to about one tenth speed and check origin, overshoot, and curve against the tokens.

- Compare type-check and build output with the baseline. Fix or explicitly report every new error.

- Without a browser, say visual feel was not verified. Report only what static checks prove.

## 6. Iterate and report

- Re-run the audit script and compare score and findings with the baseline. List fixed, remaining, and newly introduced issues separately.

- Score the result on feedback immediacy, enter and exit continuity, state completeness, rhythm consistency, reduced-motion and keyboard usability, and performance with layout stability. Rework any failing region.

- Stop when the rubric passes and more motion would only add waiting or noise. Taste belongs to the user. Report the adjustable values and how to tune them.

- Report five things: files changed, the library or component chosen per region and why, tokens and intensity used, verification evidence and unverified items, and added dependencies with licenses. Include before and after screenshots or a preview link.

- Write project-specific lessons back into the project: token values, rejected effects and reasons, and component choices. Reuse them next round instead of re-testing.

## Anti-patterns

- Wish words instead of specifications. Translate premium, smooth, and Apple-like into components, tokens, and checks.

- Several high-motion effects competing in one viewport.

- Hand-rolled number rolling, drag sorting, overlay primitives, or layout animation where a proven library fits.

- Invented registry components, props, or commands. Check the catalog or dry-run first, and say so when something cannot be confirmed.

- Motion that hides a functional problem. When data fails, an operation errors, or permission is missing, the interface says so.

- Motion that costs readability or performance. Degrade or disable heavy effects in long lists, frequently updating numbers, and low-end devices.
