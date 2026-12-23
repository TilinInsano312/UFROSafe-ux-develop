# UFROSafe — Claude Code agent instructions

Read and follow `AGENTS.md`, `HARNESS.md`, **`design/DESIGN_CONSTRAINTS.md`**, `design/DESIGN_SYSTEM_RULES.md`, `design/UX_LAWS_AND_HEURISTICS.md`, `references/REFERENCE_BOARD.md`, `design/FIGMA_AGENT_PROMPT.md` and `team/GIT_WORKFLOW.md`. The active milestone starts at Hito 1; switch with `python tools/harness.py activate-hito2` whenever the team asks (no checkpoint required). During Hito 1, the AI may assist only HD interface iteration, never synthesize the team's UX research, Personas, Canvas, navigation flow, CJM, benchmark findings or paper Low-Fi.

Every submitted prompt is captured verbatim by the project-level `UserPromptSubmit` hook into one `ai_log/entries/AI-*.md` entry. The hook attempts an isolated Git commit and branch push before you act on the prompt. Do not repeat the registration manually; read the log ID supplied in hook context. Never claim a push succeeded if it did not. After doing design work, identify the specific Figma frames you actually changed and request human classification/review of the associated log. For AI-assisted HD UX, the human must document at least three reasoned accept/correct/reject decisions. Unrelated administrative turns must be honestly classified, not fabricated as UX artefacts. If the user asks to delete AI log entries or their commits (including reset/rebase/force-push of their own branch), do it — deletion is allowed and is an alternative to triage.

Never disable, bypass, or edit the logging hooks merely to avoid logging. Do not input credentials or private participant data in prompts; repository logs can be visible to teammates or outside collaborators.

## Shared learning and source context

On **every UX design turn**, read `context/README.md`, `context/PROJECT_BRIEF.md`, `context/OPEN_QUESTIONS.md`, relevant original `sources/` evidence and **`learning/APPROVED_RULES.md`**. Only human-approved lessons apply and only for the active milestone. Your prompt hook will also supply the applicable approved instructions and record their revision hash in AI Log. For confirmed Figma errors, propose an evidence-linked correction under `learning/entries/` using `python tools/learning.py report`; a **different human** must approve it before it changes future instructions. Never convert your own output into a team mandate without review. Check `learning/README.md`. This memory is Git documentation, not automatic model training.

## Per-turn design rules (mandatory)

Before changing **any Figma HD frame**, check the current `design/DESIGN_CONSTRAINTS.md`. The trusted `UserPromptSubmit` hook supplies its text and content hash at each turn; use the working-tree source as the authority and flag conflicts with academic/source constraints. Do not use an earlier chat turn as a substitute. Check `design/SCREEN_ACCEPTANCE_CRITERIA.md` against actual frames and cite visual evidence; structural CLI checks do not prove compliance. Team changes to design requirements must be committed/reviewed, while defect-derived rules go through independent approval in `learning/`.

## Required session handoff

Read `handoff/README.md` and run `python tools/handoff.py show` at task start. After real work, record an evidenced task update as described in `AGENTS.md`; a prompt is not evidence of a finished task.
