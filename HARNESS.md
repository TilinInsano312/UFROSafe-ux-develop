# UFROSafe UX Harness — Milestone-gated workflow

## Active: Hito 1 (mandatory first)

**Gate 0 — Source intake.** Verify provided rubrics, context and original human UX artifacts under `sources/`. Read `references/SOURCE_QUALITY_NOTES.md` and mark known mismatches as unresolved. Do not silently repair source Personas/Canvas/Flow. Import `00_References` Figma page.

**Gate 1 — Scope lock.** One main flow (fast near-miss reporting), at most two secondary flows (tracking and risk map). Justify what was excluded using `scope/HITO1_SCOPE.md`.

**Gate 2 — Non-generic visual references.** Read `design/DESIGN_CONSTRAINTS.md` before styling any frame and document its project-specific rationale. Assemble human-sourced Personas/Canvas/flow/benchmark and annotated external references in `00_References`. Identify what to borrow, what to reject, and why; link at least three project-grounded design decisions. No arbitrary template look.

**Gate 3 — Components/foundations.** Define tokens, typography, interaction/touch area sizes, spacing, responsive rules, iconography, privacy and emergency patterns, and reuse Auto Layout components/variants in `03_Foundations_Components`.

**Gate 4 — Main flow first.** Build and verify `04_Main_Flow_Report`: begin report → emergency handoff if relevant → privacy → minimum data/location/category/evidence → review/submit → truthful confirmation. No fake guarantees or status data.

**Gate 5 — Secondary flows.** Build `05_Secondary_Tracking` and `06_Secondary_Risk_Map`, subordinated to the main action.

**Gate 6 — Recovery and accessibility.** Show missing data, location permissions, no photo, failure states, invalid tracking code, empty map and emergency exit. Offline behavior and official risk escalation remain pending if not validated. Test contrast, text, touch targets, cognition and one-handed use.

**Gate 7 — Clickable HD prototype.** Connect all scoped screens/states without unintended dead ends. UI Spanish. Supply accessible, understandable feedback and state transitions.

**Gate 8 — Rubric review.** A human must verify actual Figma HD frames against `design/DESIGN_CONSTRAINTS.md` and `design/SCREEN_ACCEPTANCE_CRITERIA.md` (including source/reference, rule, observed component and any exception). The CLI performs only a structural check.  Document the chain research/Canvas/Low-Fi → HD changes with sources. Review every criterion in `rubric/HITO1_RUBRIC_CHECKLIST.md` and `rubric/HITO1_GATE.json` using real links/evidence. English docs/presentation (15 minutes), Spanish UI. Do not mark tests or oral presentation finished before they occur.

**Gate 9 — Prompt log closure.** Each AI prompt has a log entry committed **before** agent use. After real human review and at least 3 reasoned decisions per artifact, `review-log` commits the completed entry. Run `audit --mode release` when ready.

### Human checkpoint and phase change

Hito 2 CANNOT START simply because HD screens exist. All Hito 1 Gate 8 and 9 evidence must be documented and reviewed by the team. To freeze the basis (after committing evidence changes):

```bash
python tools/harness.py audit --mode release
python tools/harness.py checkpoint-hito1 --reviewer "Human reviewer" \
  --figma-url "https://www.figma.com/design/ACTUAL_LINK" \
  --confirm-figma-reviewed --confirm-rubric-reviewed --push
python tools/harness.py activate-hito2 --push
```

The checkpoint stores who reviewed, the Figma link and baseline Git SHA. It is a **team sign-off**, not an automated claim of official teacher approval, and not a backup of actual Figma frames. Preserve a named Hito 1 version in Figma manually before editing it for Hito 2. Do not remove Hito 1 sources/AI logs when activating Hito 2. Release commands require a clean Git working tree.

## Hito 2 (locked until the preceding transition succeeds)

**Gate 10 — Hito 1 corrections.** Review class/peer/teaching-assistant feedback, update the Hito 1 HD design, and record what changed. Retain the original checkpoint link/version and evidence rather than rewriting history.

**Gate 11 — One AI capability.** Select precisely one bounded human-AI interaction justified by the existing human Personas and CJM; specify intelligence, user benefit, uncertainty, rights/control and affected Figma frames. Do not assert actual model performance without testing.

**Gate 12 — HAI self-audit.** Apply all 18 guidelines in `hito2/HAI_AUDIT_TEMPLATE.md`; every judgment points to a specific screen/control and justification. `Partial` has evidence for both met/unmet; `Not applicable` is justified by genuine irrelevance; changes trigger re-audit.

**Gate 13 — Failure and control design.** Analyze at least 3 IA errors with cost to people, UI response and corresponding screens; link failures to HAI guide issues. Define the autonomy contract (acts alone / acts and notifies / asks permission / never acts) according to risk and reversibility.

**Gate 14 — Evaluate and iterate.** Apply classical usability heuristics and accessibility to the complete product; plan behavior validation with users or a transparent Wizard-of-Oz demonstration. Preserve raw test provenance and separate proposal from performed test.

**Gate 15 — Deliver Hito 2.** Keep a navigable prototype on mobile/browser, an accurate AI Usage Log, complete human judgment and HAI re-audit, plus a 12-minute presentation (10 minutes English; 2-minute elevator pitch Spanish). Refer to `hito2/HITO2_RUBRIC_CHECKLIST.md` for the exact evidence expected.

## Global quality checks

- Every meaningful HD design choice must be connected to a reference and an observable UX/usability effect. Avoid generic visual patterns used without context.
- Every prompt that changes or influences UX must be committed on the contributor's branch, pushed when appropriate and later reviewed.
- Separate *course-approved facts*, *human artifacts*, *project design hypotheses*, and *pending institutional validation*.
- The CLI checks repository metadata; **only people can verify real Figma behavior or give human sign-off**.

## Addendum — automatically captured prompts from coding agents

Codex and Claude Code have project-scoped `UserPromptSubmit` lifecycle hooks; OpenCode uses its project-level `.opencode/plugins/ufrosafe-auto-log.js` `chat.message` hook. Every submitted textual turn within a trusted repository invokes `tools/prompt_hook.py`, writing an individual Markdown log (with source client, Git author, milestone, session/turn ID when available, raw prompt), creating an isolated log-only commit, and attempting to push the feature branch. The hook does **not** verify Figma designs or perform human AI-use decisions. See `team/AUTOMATIC_PROMPT_LOGGING.md` for installation, privacy limits, failures, and Hito 1/Hito 2 review rules. Only the generated log is committed by the hook; UX changes are separate.

## Continuous improvement and source context (Hito 1 and Hito 2)

At the start of **each** task: read `context/README.md`, the brief/open questions, original source evidence, and currently approved `learning/APPROVED_RULES.md`; make the HD iteration for the current milestone only. When a reviewer points out a specific mistake (wrong hierarchy, generic components, inconsistent privacy semantics, unsupported text, unmet Fitts/Hick/Nielsen/accessibility check, or broken Figma link), identify the actual screen and log ID, correct the observable defect, **propose** a reusable rule with `tools/learning.py report`, obtain approval by a second team member, and verify that it appears in approved rules. Proposed/rejected lessons do not instruct the agent. The Codex/Claude hooks and OpenCode plugin inject approved active-stage lessons into subsequent turns. No rule may remove Hito 1 restrictions, replace human-produced research artifacts, invent official UFRO facts, or activate Hito 2 early. Track changes and approvals via ordinary reviewable Git commits/PRs.

Store newly delivered project files in `context/inbox/` pending human source approval; keep original data under `sources/` as the canonical supplied evidence. `context/decisions/` is for dated, evidenced, human-approved project decisions. Document conflicting inputs as open questions rather than silently reconciling them.

## Updating visual instructions in a shared repository

Read the **Design Customization Guide** in `README.md`. A team member changes `design/DESIGN_CONSTRAINTS.md`, commits the change on their feature branch, requests another member's review, and runs `python tools/design_rules.py check`. Future trusted Codex and Claude Code prompt hooks and the OpenCode plugin reload the **current text** and record its SHA-256 revision in each AI log. A constraint is not verified merely because it was loaded: human reviewers must check the resulting Figma frames, log UX-specific judgments and preserve the Hito 1 → Hito 2 boundary.

## Gate H — continuity of UX implementation across coding agents

All stages use the `handoff/` subsystem. At task start, read `python tools/handoff.py show` after synchronizing teammate changes. At meaningful progress or session close, **record actual actions** (never automatically infer completed work from submitting a prompt), including task ID, state, evidence, AI log reference and next action. Each entry is Git committed to its author's branch. Only a different human can mark an entry evidence-reviewed via `handoff.py verify`. After team PR merges, regenerate shared `CURRENT_HANDOFF.md`, `PROGRESS.md`, `TASKS.md`, `DECISIONS.md` with `handoff.py refresh --commit`. Hito 1 closure still relies on separate UX rubric sign-off; use reviewed Hito 1 handoff as context for Hito 2, not as approval.
