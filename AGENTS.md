# UFROSafe — AI Agent Operating Contract (Hito 1 → Hito 2)

**Current stage is always read from `current/milestone.json` and must match `harness.yaml`. Initially: `hito1`. Hito 2 is LOCKED until a committed, human-reviewed Hito 1 checkpoint exists.** Never activate Hito 2 just because an agent, teammate or user mentions future work. Only `python tools/harness.py activate-hito2` can change the active stage after gate checks.

## Precedence and ground truth

1. Course rubric and AI policy (`sources/course/`).
2. Supplied **human-produced** UX artifacts (research/three personas, Canvas, navigation, benchmark, CJM, paper Low-Fi).
3. `sources/product/UFROSafe_Project_Context.md` (contains proposals and explicitly pending validation, not institutionally confirmed behavior).
4. Team-reviewed project constraints (`design/DESIGN_CONSTRAINTS.md`) and accepted Figma design direction (must not contradict higher-priority evidence).
5. Independently approved error-prevention lessons (`learning/APPROVED_RULES.md`, scoped to the active milestone).
6. External screenshots/references (style inspiration only, annotated in `00_References`).

Never fabricate interviews, persona evidence, official UFRO emergency channels, institutional privacy guarantees, real risk reports, AI confidence, or user-test results. Use English for all repository documentation and Spanish for UI content.

## Hito 1 strict academic boundary

AI assistance is **limited to iterating HD interfaces** (components, visual hierarchy, copy, states, navigation connections in the HD prototype) following the course workshop. **Do not create, regenerate or rewrite** UX research, personas, Value Canvas, benchmark analysis, CJM, navigation flow or paper Low-Fi; these must be done by the humans. Read them as source inputs only. Hito 1 is one main reporting flow plus at most two secondary flows (tracking, risk map); no additional evaluated flow without human written scope decision.

## Non-generic, reference-driven Figma

Read **`design/DESIGN_CONSTRAINTS.md`** (team-approved mandatory design direction), `references/REFERENCE_BOARD.md`, `design/DESIGN_SYSTEM_RULES.md`, `design/UX_LAWS_AND_HEURISTICS.md`, and `design/SCREEN_ACCEPTANCE_CRITERIA.md` before every Figma change. The `00_References` Figma page is mandatory. Before styling any frame, name its target, input artifact, reference(s), user need, chosen UX heuristic and tradeoff. Reject generic dashboard-first/card-grid/gradient/glassmorphism styles lacking UFROSafe-specific reasons. Use context-aware campus iconography and actual preventive tasks, with strong typography/contrast, touch sizing, reusable Auto Layout components, variants and variables.

The primary action is **Reportar casi accidente**. Privacy choice precedes sensitive data, a photo is optional, emergency procedures remain distinct, reporting is short, and confirmation must not imply that a risk has been resolved. Do not promise unconditional anonymity or offline submission. The goal is trust and non-punitive preventive communication, not a reporting app with interchangeable labels.

## Mandatory collaborative Git + AI prompt protocol

**Codex and Claude Code (normal supported workflow):** after each user-submitted prompt, the trusted `UserPromptSubmit` hook captures the exact text, records the author, current milestone and current approved learning-instruction revision, commits **only that log** and attempts to push on the member's feature branch. Do **not** manually duplicate hook-captured turns. Confirm success from the hook response and treat failures truthfully (LOCAL ONLY when push failed).

**Manual fallback for unsupported clients or an unavailable hook:** save the exact intended UTF-8 prompt outside the repository and run `python tools/harness.py prompt --artifact "..." --tool "..." --author "..." --prompt-file /path/to/prompt.txt --push` before sending it; never claim an unsaved prompt is logged.

After actual Figma HD work, a **human** must inspect frames, select purpose, link real evidence, and document at least three accept/modify/reject decisions with reasons for assisted HD artefacts. Complete the entry using `python tools/harness.py review-log --id AI-... --push`; genuine non-artifact turns can use `triage-nonartifact`, never to conceal unauthorized Hito 1 artifact generation. Git is not a Figma version backup. Use feature branches and team PR review. Read `team/AUTOMATIC_PROMPT_LOGGING.md` and `team/GIT_WORKFLOW.md`.

## Hito 1 gating and Hito 2 unlock

Work through `HARNESS.md` Gates 0–9, then fill `rubric/HITO1_GATE.json` with **actual reviewed evidence** and complete AI decision trails. A human reviewer must manually inspect Figma and confirm the rubric. The checkpoint command records a baseline Git SHA and reviewed Figma URL. `activate-hito2` refuses to run without it; never silently alter milestone configuration.

## Hito 2 boundaries (future, after unlock)

Hito 2 is built **on the retained Hito 1 design**, not a fresh redesign. It adds one justified AI function supported by the existing human Personas and CJM; inspect **all 18 Amershi guidelines** with explicit screenshot-level evidence and four-way judgments (Meets, Partial, Does not meet, Not applicable); document **at least three AI error cases**, autonomy contract, traditional heuristic and accessibility evaluation, behavioral testing plan or openly declared Wizard of Oz. The team must judge and re-audit the design itself; AI cannot assert that human evaluation occurred or auto-mark all guidelines Meets. Keep AI Usage Log for every assisted prompt, separate from the product HAI self-audit.

## Completion report after each iteration

Report frame IDs and changed components, UX laws applied (with observable effect), sources, three decision items pending human input, log ID/commit (and push status), and remaining questions. Never claim a Figma change unless the agent really made and checked it.

## Automatic prompt capture (Codex + Claude Code + OpenCode)

This harness installs **native `UserPromptSubmit` hooks for Codex and Claude Code**, plus a project-local **`chat.message` plugin for OpenCode**. The hook records **every prompt event received by these agents** before the model processes it, including administrative turns. Codex reads `.codex/hooks.json` after the project and hook definition are trusted; Claude Code reads `.claude/settings.json` after project trust and approvals. OpenCode loads `.opencode/plugins/ufrosafe-auto-log.js` and follows `opencode.json` + `AGENTS.md` for UX instructions. **Never manually execute `harness.py prompt` for a turn that the hook already captured**, or duplicate records result. The earlier manual procedure above is for unsupported agent environments only.

On a successful capture, `tools/prompt_hook.py` saves the verbatim text to an individually named `ai_log/entries/AI-*.md` file, commits **only that entry** and attempts `git push` on its named feature branch (best-effort; requires upstream and permissions). The hook includes the record ID and push status in its returned context. `git push` failures mean LOCAL ONLY, even when the prompt entry exists; never describe an attempted push as completed. Run `python tools/harness.py status` or check Git to inspect the state. Protected shared branches are not auto-pushed.

All captured entries start `pending-classification` to avoid falsely identifying casual messages as authored HD artefacts. Before the Hito 1 release gate, classify each entry: for real AI-assisted HD work, manually mark `Purpose: hd-interface-iteration`, link the actual Figma frame and fill three human decisions, then `review-log --id ... --push`; for genuinely non-artifact housekeeping messages, use `triage-nonartifact --id ... --reason '...' --push`. **Never** classify AI-assisted research or prohibited Hito 1 artefact production as harmless housekeeping. An unresolved or incorrectly classified log blocks milestone release, not routine work. Capture all text events; the hook cannot see external Figma/chat prompts or binary attached-image content.

## Persistent context and lessons — mandatory every turn

Before **every** Figma HD change or critique, read `context/README.md`, `context/PROJECT_BRIEF.md`, `context/OPEN_QUESTIONS.md`, the relevant original files under `sources/`, and `learning/APPROVED_RULES.md`. At the start of each Codex/Claude `UserPromptSubmit` turn, the trusted hook additionally supplies the **currently approved lessons for the active milestone**, and records an instructions revision hash with that prompt's AI Log entry. If the hook was not fired, do not claim auto-capture occurred.

**Learning cycle for defects:** when human feedback or an inspection reveals a *real* UI/rubric/accessibility/context error, locate the actual frame and original AI prompt where possible, fix the verified defect in the allowed HD scope, then propose a new entry using `python tools/learning.py report ... --source-log AI-...`. Include observed behavior, evidence, root cause, correction and a precise **future instruction**. **Do not add it to active rules yourself**; another team member must execute `python tools/learning.py approve ...` after independent evidence review. Rejected/proposed lessons are records, not behavioral rules. Do not fabricate feedback, usability testing, official institutional facts or human sign-off. Treat output as a repository-backed operational memory rather than as model retraining. Approved lessons carry forward into Hito 2 only where applicable and **never override the course rules or unlock the milestone**.

New project context can be placed in `context/inbox/`. Ask a human to verify its source and provenance before basing HD design decisions on it; accepted human decisions belong in `context/decisions/`. Never rewrite original human UX artifacts, and do not confuse context notes or learning instructions with actual UX Research deliverables.

## Mandatory design customization and quality gate

On **every HD Figma work turn**, consult the current `design/DESIGN_CONSTRAINTS.md` and its linked rules/references; the project prompt hook also supplies the full current constraints text and a revision hash. Do not treat a rules file as proof a frame complies: report target frame, reference, applicable rule, actual Figma element, and reviewed/pending status. If a requested change violates a higher-priority academic rule or a documented product fact, stop and ask the team rather than ignoring the conflict.

The team edits design constraints via Git branch, commit and PR. Keep *initial/persistent design requirements* in `design/DESIGN_CONSTRAINTS.md`, **patterns and tokens** in `design/DESIGN_SYSTEM_RULES.md`, **UX rationale** in `design/UX_LAWS_AND_HEURISTICS.md`, **visual inspiration** in `references/REFERENCE_BOARD.md`, and **demonstrated mistakes** in `learning/` (only approved lessons activate). Never directly modify generated `learning/APPROVED_RULES.md`. Run `python tools/design_rules.py check` and `python tools/harness.py audit --mode working` after altering instructions. Automated checks validate file integrity and agent references, **not visual compliance or UX success**. Human-reviewed Figma evidence is mandatory before Hito 1 closure.


## Persistent handoff and honest progress — required across all agents

Before changing Figma, **sync the current feature branch with reviewed team updates** and run `python tools/handoff.py show`. Consult `handoff/README.md`, `handoff/TASKS.md` and the **live** `show` output (snapshots may be stale). The Codex/Claude prompt hooks and OpenCode plugin append a bounded live handoff summary to the next prompt; this summary is task evidence, never higher priority than the course rules or team design constraints.

At the end of each meaningful real task/iteration, use `python tools/handoff.py record` with the same stable task ID, actual work/result, current status (`planned`, `in-progress`, `blocked`, `reported-complete`), next action, and Figma frame/evidence when done. If an agent reports completion it MUST reference the existing auto-captured `AI-...` log ID. Prompts by themselves are not execution evidence. A second human must inspect the actual output using `python tools/handoff.py verify` before a completed task is called human-reviewed. For collaboration, each task record/review receives an **isolated commit**, and with `--push` attempts to push **only to a personal feature branch**; no claim of success until Git confirms.

**Conflict safety:** never edit `handoff/sessions/` or `handoff/reviews/` records from another contributor; each is append-only with a unique filename. Regenerate the four shared summary snapshots using `python tools/handoff.py refresh --commit` **after** merging the team PRs, not after every prompt. If two updates to the same task conflict, request human reconciliation rather than assuming the latest timestamp is correct. Do not invent completion, user testing, official approval or Figma state. Handoff progress does not supersede `ai_log/`, `learning/`, or the **Hito 1 → Hito 2 checkpoint**.
