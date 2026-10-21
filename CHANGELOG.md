# UFROSafe UX Harness — Version Notes

## v5 — Team-controlled Figma constraints and rules loading

- Added `design/DESIGN_CONSTRAINTS.md` with mandatory non-generic HD visual, interaction, accessibility, UX-law, prohibited-pattern and review requirements.
- Added comprehensive **Design Customization Guide** and migration notes to root `README.md`.
- Codex and Claude Code agent policy now explicitly requires the current constraints, UX laws, design-system rules, approved lessons and reference board before editing HD frames.
- Trusted `UserPromptSubmit` captures the current **full design constraints text** per turn, injects it into agent context and stores a short `Design constraints revision` SHA-256 in the auto-created AI Usage Log entry.
- Added `tools/design_rules.py check|show|revision`; repository audit, local doctor and CI audit structurally validate rules and agent file references. **This is not automatic verification of Figma screens.**
- Expanded per-screen human evidence expectations and smoke tests for rule updates and missing rule handling.
- Preserved required Hito 1-first workflow, Hito 2 unlock gate, separate Git commits/push attempts per prompt and independent approval for learned errors.

## v4 — Persistent project context and approved learning history

Previous release added `context/`, `learning/` and approved-lesson injection to the team workflow.
