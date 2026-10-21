# UFROSafe UX Harness — Collaborative Figma workflow (Codex / Claude Code / OpenCode)

This is a **Git-managed UX design harness** for UFROSafe, a mobile near-miss / unsafe-condition reporting concept at Universidad de La Frontera. It enforces a **strict Hito 1 → Hito 2 sequence** and a reviewable **one-Git-commit-per-AI-prompt** trail before each UX-related agent invocation. Source images/Canvas/Personas/benchmark are human input: no AI-generated replacements for Hito 1 research/formalization.

## CI and existing AI logs (v6.1 regression fix)

**Keep real team history.** Each captured prompt is supposed to create an `ai_log/entries/AI-*.md` file in the shared Git repository. Those files must remain tracked and auditable. The integration tests, however, expect a fresh test repository and must NOT treat real AI logs as test fixtures.

The integration suites now use `tests/fixture_helpers.py` to construct a **separate temporary test repository**. It excludes only the copied prompt and learning entry records, plus any copied Hito 1 checkpoint; it resets milestone state to Hito 1 and regenerates test-only approved rules. It does **not** delete or rewrite anything in the real working repository. This prevents false failures such as `Expected 1 log, got 2` after the first legitimate team prompt is committed.

Run the same workflow steps locally before opening a PR:

```bash
python tools/harness.py audit --mode working
python -m unittest discover -s tests -v
```

**Do not run `git rm ai_log/entries/AI-*.md` to make tests green.** If `audit --mode working` reports a malformed real log, fix that specific entry through its documented review/triage workflow; don't hide it from the audit. `audit --mode release` intentionally remains stricter and requires a completed human review before closing Hito 1.

## Updating an existing team repository (v4/v5 → v6)

**Do not replace the team's existing `ai_log/entries/`, `learning/entries/`, `learning/APPROVED_RULES.md`, `context/` intake/decisions, or reviewed evidence with clean template copies.** These directories may already contain real collaborative history. Back up or commit your current branch first; copy only the new/changed instructions and tools, inspect `git diff`, and merge through a pull request. If the repository already customized AGENTS/CLAUDE design rules, reconcile rather than overwrite them. The package includes baseline source artifacts only for new setups.

When upgrading from v5, add only `opencode.json` and `.opencode/plugins/ufrosafe-auto-log.js`, and merge updated instructions, tools and tests; keep the existing team logs and context.

For **new team rules**, edit `design/DESIGN_CONSTRAINTS.md` once the update is merged. Next prompts load it through the configured Codex/Claude hooks or OpenCode plugin after client setup. No model training occurs. Run `python tools/design_rules.py check` and `python tools/harness.py audit --mode working` after the upgrade.

## First-time repository setup (each collaborator)

Prefer to place the **contents of this harness at the repository root** (GitHub Actions discovers `.github/workflows/` only at the repository root). If installing it in a subfolder of an existing repository, copy `.github/workflows/harness-audit.yml` to the repository-root `.github/workflows/` and adjust its working paths. Configure a Git author, a dedicated team feature branch and local hooks:

```bash
git init  # only if not already inside a Git repository
git config user.name "Your name"
git config user.email "you@example.com"
python tools/harness.py install-hooks
git add .
git commit -m "chore: initialize UFROSafe UX harness"
git switch -c ux/your-name-hito1
# Set 'origin' and upstream for an existing shared remote, then push this feature branch.
```

For an existing repository, do **not** run `git init`; copy the harness into the clone, commit once, enable hooks and work in a branch. Do not share real credentials or research participant identifiers in log entries.

## Design Customization Guide — where team rules belong

To give Codex, Claude Code or OpenCode **new restrictions, preferred UI patterns, accessibility targets or UX laws**, edit **[`design/DESIGN_CONSTRAINTS.md`](design/DESIGN_CONSTRAINTS.md)**. It is the mandatory, reviewable team policy for high-definition Figma iteration, and is intentionally independent from the `learning/` system.

| What you want to define | Edit this file | Example |
|---|---|---|
| Permanent **dos/don'ts**, interaction restrictions, visual style and prohibited generic layouts | `design/DESIGN_CONSTRAINTS.md` | No repetitive rounded cards; put privacy choice before sensitive inputs |
| Figma tokens, spacing/type/color, components, variants, states | `design/DESIGN_SYSTEM_RULES.md` | `action/primary`, `surface/base`, button variants |
| UX laws, heuristics and **why/how** to apply them | `design/UX_LAWS_AND_HEURISTICS.md` | Fitts → larger primary button; Hick → progressive disclosure |
| Screenshots, competitors, inspirational patterns and anti-references | `references/REFERENCE_BOARD.md` (+ `references/external/` for approved inputs) | Annotated visual direction, what to keep or reject |
| Acceptance criteria and **human-checked** screen evidence | `design/SCREEN_ACCEPTANCE_CRITERIA.md` | Actual frame URL, constraint, control and pass/fail |
| Original app facts and human-supplied artifacts | `sources/`; intake new human material via `context/inbox/` | Preserve Personas, Canvas, original flow, course DOCX |
| Verified mistake and reusable remedy **after independent approval** | `learning/entries/` via `tools/learning.py` | Avoid repeating a reported privacy-order error |
| Agent's global stage, academic and logging behavior | `AGENTS.md` (Codex / OpenCode), `CLAUDE.md` (Claude Code) | Must read rules, obey Hito 1-only HD scope |

### Example: add a new rule (reviewed by the team)

1. Open `design/DESIGN_CONSTRAINTS.md`, add an actionable sentence to the appropriate section, and specify when it applies (all HD screens or named frames). Include the user need, relevant reference and UX-law rationale. Example: *“In the reporting flow, keep `Reportar casi accidente` the only filled primary call to action; secondary actions must use a quieter treatment, because the critical action should be recognizable immediately (Von Restorff).”*
2. If the rule demands a token or component change, update `design/DESIGN_SYSTEM_RULES.md`. If it introduces a pattern or law, link `design/UX_LAWS_AND_HEURISTICS.md` and a real reference in `references/REFERENCE_BOARD.md`.
3. Validate structure before sharing:

   ```bash
   python tools/design_rules.py check
   python tools/harness.py audit --mode working
   ```

4. Commit the design-rule files on **your feature branch**, push and request a pull request review from another member. Example: `git add design/DESIGN_CONSTRAINTS.md && git commit -m "docs(ux): require clear primary report action" && git push`. Avoid committing unrelated changes.
5. Once teammates pull/merge the rule, their **next trusted Codex / Claude Code / OpenCode prompt** reloads the **current full design constraints text** through `UserPromptSubmit`. Each automatic AI Log entry records `Design constraints revision` (a SHA-256 prefix) as well as the prompt and approved learning revision. Agents are also instructed explicitly in `AGENTS.md`, `CLAUDE.md` and `design/FIGMA_AGENT_PROMPT.md` to read the rule file and the linked documents before editing Figma.
6. After the design iteration, **a human** checks the actual Figma frame against `design/SCREEN_ACCEPTANCE_CRITERIA.md`, records evidence and three reasoned accept/correct/reject decisions in the AI Usage Log. Only mark the Hito 1 gate complete after human verification of the requirements and prototype.

**Important distinctions:** `design/` contains **rules the team intends to enforce**. `learning/` contains **observed errors and independently approved prevention lessons**; do not edit generated `learning/APPROVED_RULES.md` directly. `context/` describes the **real project**, and `references/` collects **visual inspiration/evidence**. Visual references are not proof of a UX law or research. Project constraints never override the course policy: during Hito 1 AI only assists **HD interface iteration**, not research, Personas, Canvas, flows or Low-Fi. Hito 2 remains locked until the reviewed Hito 1 checkpoint.

**What is automatic and what is not:** The hook loads the current mandatory design constraints on each supported agent turn and records their revision. The CLI checks missing sections and links. **Neither can inspect Figma frames automatically or guarantee the model obeyed the rules**; a human must verify screen-level compliance. Hooks also require each teammate to enable/trust them locally. If a hook fails, its failure is surfaced; do not assume logging or design-rule loading occurred. The user prompt should never be sent around the hook as a workaround.

## Every Codex / Claude Code / OpenCode prompt — automatic AI Usage Log

**Normal team workflow:** configure/trust project `UserPromptSubmit` hooks in Codex/Claude Code, or the local `chat.message` plugin in OpenCode, **once per collaborator** (see `team/AUTOMATIC_PROMPT_LOGGING.md`). Then send prompts normally. The hook captures verbatim text, author, tool, session, hito and revision of approved learning instructions; writes an `ai_log/entries/AI-*.md` file; commits only that file; and attempts best-effort push on the member's upstream feature branch. No prompt text file is necessary. Pushes can fail; check the hook response. Direct browser/Figma conversations are **not** captured.

After an HD iteration, a human reviews actual Figma frames, edits the relevant AI Log entry to document outcome, cited reference, real frame URLs, purpose and **three justified decisions**, then executes:

```sh
python tools/harness.py review-log --id AI-... --push
```

Non-artifact setup questions can be honestly triaged with `python tools/harness.py triage-nonartifact --id AI-... --reason 'Specific rationale...' --push`, but this does not permit AI-generated Hito 1 research/formalization. AI Log completeness does not verify actual Figma results.

**Fallback only when neither native hook is available:** save the exact UTF-8 prompt to `/tmp/ufrosafe-prompt.txt` and execute `python tools/harness.py prompt --artifact "..." --tool "..." --author "..." --prompt-file /tmp/ufrosafe-prompt.txt --push` **before** contacting the unsupported agent. Never use this fallback for a prompt that the hook already recorded.

## Hito 1 → Hito 2

`current/milestone.json` starts at **hito1**. Hito 2 instructions/templates are available but must not be used to start design work yet. Finish Hito 1 and human-review `rubric/HITO1_GATE.json` and the actual Figma file. Only then run:

```bash
python tools/harness.py audit --mode release
python tools/harness.py checkpoint-hito1 --reviewer "Your name" \
  --figma-url "https://www.figma.com/design/REAL_PROJECT_LINK" \
  --confirm-figma-reviewed --confirm-rubric-reviewed --push
python tools/harness.py activate-hito2 --push
```

Activation stores a Git baseline and leaves Hito 1 intact. Save a Figma version/snapshot manually; a Git commit cannot snapshot server-side Figma designs. Hito 2 extends the reviewed Hito 1 result with one human-AI feature, all 18 HAI guidelines, error design, autonomy and evaluation.

## Day-to-day commands

```bash
python tools/harness.py status
python tools/harness.py audit --mode working
python tools/harness.py list-logs
python tools/harness.py list-logs --output .generated/AI_USAGE_LOG.md
```

- `AGENTS.md` — binding AI agent policy and stage boundaries.
- `HARNESS.md` — Figma construction and course gates.
- `harness.yaml` + `current/milestone.json` — milestone controls.
- `references/`, `sources/`, `scope/`, `design/`, `rubric/` — Hito 1 sources and screen/rubric rules. Start with **`design/DESIGN_CONSTRAINTS.md`** for mandatory design restrictions.
- `hito2/` — inactive extension templates for the second delivery.
- `ai_log/entries/` — Git-committed one-prompt-per-file history.
- `context/` — grounded project brief, unresolved questions, human source intake and decisions.
- `learning/` — reviewed error history and instructions reused across agent turns.
- `team/GIT_WORKFLOW.md` — branching, push failures, code review and collision-free logs.
- `.github/workflows/harness-audit.yml` — central automated structural checks for PRs.

**Language:** Repository and presentation material in English; user-facing Figma UI in Spanish. Hito 1 presentation 15 minutes; Hito 2 presentation 12 minutes (10 minutes English, two-minute Spanish pitch).

## Automatic prompt capture — Codex / Claude Code / OpenCode

The repository includes Codex `.codex/hooks.json`, Claude Code `.claude/settings.json` and OpenCode `.opencode/plugins/ufrosafe-auto-log.js` / `opencode.json`. All three invoke the shared `tools/prompt_hook.py` on **captured submitted text turns** (`UserPromptSubmit` for Codex/Claude, `chat.message` for OpenCode). Once the project and hook definition have been trusted in each local client, your normal message **automatically creates an AI Usage Log entry**, Git commit and a **best-effort** push of the contributor's feature branch. No manual `prompt.txt` file is needed for these three agents. Note that separate Figma / browser chats are not captured.

**Before using with teammates:** `git config user.name 'Your Name'`, `git config user.email 'you@example.com'`, create a `ux/...` branch and run `git push -u origin HEAD`. Start Codex and trust the hook via `/hooks` (and trust the project); start Claude Code and trust its project hook settings. Verify one real test prompt, one local commit and a successful remote push. Logs containing raw prompts may expose private information to repository readers: never paste secrets or participant identities into prompts. Read **`team/AUTOMATIC_PROMPT_LOGGING.md`** for Windows notes, troubleshooting and the human review lifecycle.

Hito 1 remains active. Auto-capture does not authorize AI research; the record's purpose starts as `pending-classification` until a human identifies whether it actually assisted an HD interface or was only an administrative message. Every UX HD artifact assisted by AI still needs a reviewed log with three reasoned design decisions. Hito 2 remains locked until the human-reviewed Hito 1 gate is completed.

Run `python tools/harness.py doctor` on each teammate's clone to check its Git author/upstream and the shared hook/plugin configurations. Then send one harmless **real** Codex/Claude Code/OpenCode prompt as a smoke test; `doctor` cannot verify that the client actually trusted or fired the hook.

## New: repository-backed memory of UX mistakes and project context

Use `context/` as the consistent entry point to the project brief, unresolved institutional questions, and newly delivered evidence. Original course DOCX, source context markdown, and human-created UX images remain under `sources/` (do not regenerate research as AI work in Hito 1). New human-supplied context goes into `context/inbox/` until reviewed, and verified project decisions go into `context/decisions/`.

The `learning/` folder remembers real mistakes and human-reviewed corrections **across Codex and Claude Code sessions**. Each proposed lesson has observed error, root cause, concrete Figma/source evidence, correction, reusable instruction, milestone applicability, an optional AI Log ID, a reporting member and a distinct reviewer. Use `python tools/learning.py report --help` and `python tools/learning.py approve --help`. Approval regenerates `learning/APPROVED_RULES.md`; future hooked prompts receive only human-approved rules applicable to the active milestone. The hook records the rules revision digest alongside each prompt. Every learning report/review makes an isolated Git commit; add `--push` to attempt branch sync. Run `python tools/learning.py check` or the regular harness audit to verify consistency. This is **versioned organizational memory, not model fine-tuning**. See [learning/README.md](learning/README.md).

## OpenCode setup and behavior (v6)

OpenCode reads project-wide [`AGENTS.md`](AGENTS.md) and explicitly loads the design, UX law, reference, project context, and approved lesson files listed in [`opencode.json`](opencode.json). A **local project plugin** at [`.opencode/plugins/ufrosafe-auto-log.js`](.opencode/plugins/ufrosafe-auto-log.js) intercepts textual user messages via `chat.message`. The plugin invokes the same Python logger as Codex/Claude **before the agent processes the message**. The logger creates a separate log, isolated commit and best-effort upstream push; OpenCode receives the latest rules afterwards. These are executable project files: **review before running OpenCode**.

To use it, start OpenCode from the repository root, on your own `ux/` branch with Git author and upstream configured. Install Python 3.11+ and Git. OpenCode loads `.opencode/plugins` automatically when starting; restart it after adding or changing the plugin. If Python is not found, configure `UX_HARNESS_PYTHON` with the local Python executable. On Windows the plugin defaults to `py -3`. Test with a non-sensitive prompt, then verify `ai_log/entries/`, `git log -1`, and the remote branch. Run `python tools/harness.py doctor` before testing.

**Not an automatic Figma audit:** OpenCode messages logged through the plugin still require human classification and three reasoned decisions for HD-assisted artefacts. Attachment bytes, conversation text sent to external Figma/browser apps, and prompts from other installations without the plugin are outside this capture. Pushes may fail and must be reconciled. Do not paste keys, personally identifiable research details, or confidential source content into Git-recorded prompts. See `team/AUTOMATIC_PROMPT_LOGGING.md` for the complete procedure.

## Handoff — preserve real progress across Codex, Claude Code and OpenCode

The `handoff/` area records **what was actually done**, not just what the team asked the AI to do. Read [handoff/README.md](handoff/README.md) for full commands, Git rules and evidence examples.

| Location | Purpose |
|---|---|
| `handoff/sessions/HO-*.json` | One committed, immutable task update per actual change, with task ID, author, milestone, status, evidence, prompt ID and next action |
| `handoff/reviews/RV-*.json` | Independent human inspection of a specific reported-complete update |
| `handoff/CURRENT_HANDOFF.md` | Regenerated snapshot: last update, blockers, next actions |
| `handoff/PROGRESS.md` | Regenerated progress by task; distinguishes claimed work from verified work |
| `handoff/TASKS.md` | Regenerated open/completed task overview |
| `handoff/DECISIONS.md` | Trace of reported rationale, not formal project approval |

At the start of any session **sync your branch first** and run:

```bash
python tools/handoff.py show
```

After finishing work, record one update per task. When an AI reports completion, include the actual corresponding AI Log ID and a real Figma frame URL or evidence:

```bash
python tools/handoff.py record --task-id UX-HD-01 --title "Privacy selection" \
  --state reported-complete --summary "Updated the privacy choice flow in Figma" \
  --agent opencode --author "Teammate A" --ai-log AI-REAL-ID \
  --figma-url "https://www.figma.com/design/REAL_ID/..." \
  --next-action "Independent human UX review" --push
```

A teammate then verifies the real evidence using `python tools/handoff.py verify --help`. After all team branches/PRs are integrated, a coordinator runs:

```bash
python tools/handoff.py refresh --commit --push
python tools/handoff.py check
```

**Why summaries are not rewritten on each prompt:** team members work on separate Git branches, so editing one shared `CURRENT_HANDOFF.md` on every prompt would cause recurring merge conflicts. The per-task records are written/committed independently; `handoff.py show` computes the latest *locally available* state on demand, and a coordinator refreshes the human-readable snapshots from merged records. The automatic prompt hooks also supply a short live handoff summary, but cannot see or assert changes in Figma. Git push failures remain local-only. The Hito 1 checkpoint and Hito 2 lock are unchanged.
