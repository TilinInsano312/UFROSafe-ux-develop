## v7 — Evidence-first collaborative handoff

- Added `handoff/` live task status, append-only per-agent session updates, and independent human review records.
- Added `tools/handoff.py` (`show`, `record`, `verify`, `refresh`, `check`).
- Codex / Claude Code / OpenCode prompt context includes current locally merged handoff summary; Hito 1 and AI Log gates remain unchanged.
- Git collision avoidance: per-update commits; regenerate shared dashboards after merge.
- Added integration tests and README instructions.

# UFROSafe UX Harness — Version Notes

## v6 — OpenCode collaborative prompt capture

- Added `opencode.json` containing explicit rule/context/reference instructions for OpenCode.
- Added project-level `.opencode/plugins/ufrosafe-auto-log.js` that intercepts `chat.message` and delegates prompt recording to the common Python logger.
- OpenCode turns now record original textual content, member, session, active milestone, design/learning revisions, isolated commit and best-effort push; latest approved rules are appended to agent context after logging.
- Extended `doctor`, repository audit and team documentation for OpenCode. The runtime plugin still requires a smoke test in a trusted OpenCode installation.
- Kept the academic Hito 1-first gate, Hito 2 hold, human 3-decision review and team-approved learning unchanged.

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
