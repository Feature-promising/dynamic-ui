# Dynamic UI Polish

An agent skill for polishing the dynamic behavior of an existing interface: enter and exit motion, state transitions, hover and press feedback, loading states, layout continuity, animated numbers, drag sorting, easing, and motion rhythm.

It works as a closed loop: audit the current interface, diagnose dynamic problems, choose the smallest fitting component set, edit the code with shared motion tokens, verify in preview, and iterate. Function, content, and visual identity stay intact.

## Install

Copy this directory into your agent's skills folder:

```bash
# Claude Code
cp -r dynamic-ui-polish ~/.claude/skills/

# Codex
cp -r dynamic-ui-polish ~/.codex/skills/
```

Or clone it directly into place:

```bash
git clone https://github.com/Feature-promising/dynamic-ui.git ~/.claude/skills/dynamic-ui-polish
```

## Use

Give your coding agent an existing page, screenshot, or frontend project and ask it to polish the dynamic UI. Examples:

- "Polish the motion on this dashboard. Keep the layout and content."
- "This login page feels stiff. Fix the feedback and transitions."
- "Audit this interface for dynamic problems, then fix them and show before and after."

The skill defaults to a subtle intensity level, preserves the existing design, and verifies mid-animation frames, keyboard paths, mobile layout, and reduced-motion behavior before reporting.

## Contents

- `SKILL.md` — the workflow: baseline, audit, selection, implementation, verification, iteration.
- `references/library-selection.md` — when to use Motion, Animate UI, NumberFlow, dnd kit, React Bits, Magic UI, Liquid Glass React, and Bézier Easing, and when to use none of them.
- `references/motion-tokens.md` — duration, easing, spring, scale, and displacement starting values, intensity levels, state recipes, and reduced-motion rules.
- `scripts/audit_ui.py` — a dependency-free static audit that scores a frontend project and reports dynamic problems with file and line evidence.

## Audit script

```bash
python3 scripts/audit_ui.py <project-path>
python3 scripts/audit_ui.py <project-path> --json
```

It scans HTML, CSS, JavaScript, TypeScript, Vue, Svelte, and Astro sources for missing reduced-motion handling, layout-property animation, weak easing, missing press and focus feedback, overlays without enter or exit motion, hard-jumping numbers, hand-rolled drag, async work without loading states, and similar issues. The score reflects static signals only. Feel still needs browser verification.

## Principles

- Concrete references and numeric tokens beat wish words.
- One core motion plus one supporting effect per viewport.
- Animate transform, opacity, and filter. Keep layout stable.
- Feedback binds to real events, including failure.
- Reduced motion, keyboard, and touch ship with the animation.
- Stop when the rubric passes. More motion is not more polish.

## License

Apache-2.0. See [LICENSE](LICENSE).
