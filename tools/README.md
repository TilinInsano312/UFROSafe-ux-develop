# Harness CLI — Python 3.11+ (stdlib only)

`python tools/harness.py status` — current milestone and open/reviewed AI entries.

`python tools/harness.py install-hooks` — local opt-in Git pre-commit and pre-push hooks; run once per clone.

`python tools/harness.py prompt --artifact "A01 / Privacy" --tool "ChatGPT + Figma" --author "Name" --prompt-file /tmp/prompt.txt --push` — automatically create and **commit only the prompt entry before sending** the text to the agent. `--push` shares it if upstream is configured.

`python tools/harness.py review-log --id AI-... --push` — validate output evidence and three human decisions, mark reviewed and commit the changed log.

`python tools/harness.py list-logs` — dynamic index (no shared index merge conflicts). `--output .generated/AI_USAGE_LOG.md` optionally writes a generated copy.

`python tools/harness.py audit --mode working` — verify structure and draft/reviewed entries while working. `--mode release` — verify all entries reviewed; Hito 1 also requires gate evidence.

`python tools/harness.py checkpoint-hito1 --reviewer "Name" --figma-url https://www.figma.com/design/... --confirm-figma-reviewed --confirm-rubric-reviewed --push` — human sign-off; requires clean Git state, all Hito 1 rubric fields evidenced and zero Draft entries.

`python tools/harness.py activate-hito2 --push` — blocked without a committed Hito 1 checkpoint. Commits the milestone transition; subsequent prompts belong to Hito 2.

Neither CLI nor hooks can inspect Figma's server-side design or capture prompts typed directly in other apps. They validate repository records and stage transitions only.

## Automated message hooks

`tools/prompt_hook.py` consumes a Codex / Claude Code `UserPromptSubmit` JSON event or normalized OpenCode `chat.message` event from **stdin** and emits the supported hook decision/context JSON to stdout. It uses `harness.py` for entry format and milestone state, then saves/commits only the newly captured entry and attempts a feature-branch push. Called automatically by `.codex/hooks.json`, `.claude/settings.json` or `.opencode/plugins/ufrosafe-auto-log.js` after user setup/trust. Use manual `harness.py prompt` only as fallback where hooks are unavailable. Read `team/AUTOMATIC_PROMPT_LOGGING.md`.

## Persistent UX learning commands

`python tools/learning.py report --help` — version and commit a proposal to prevent a verified mistake; never activates it immediately. `--push` attempts branch sync.

`python tools/learning.py approve --id ERR-... --reviewer 'Different Member' --reason 'Concrete independent verification...' --push` — activate an approved instruction in `learning/APPROVED_RULES.md`, with an isolated commit (also works as `reject` without activation).

`python tools/learning.py list` — display proposed, approved and rejected lessons. `python tools/learning.py check` — verify schema, source log links and a non-tampered generated instruction file.

## Mandatory Figma design customization checks

`python tools/design_rules.py check` — validates that `design/DESIGN_CONSTRAINTS.md` includes the mandatory actionable sections, links to patterns/laws/references, and is explicitly required by both agent entrypoints and the Figma prompt. `revision` prints a short SHA-256 prefix; `show` prints current rules. All of these are **structural only**, not a Figma accessibility or usability inspection.

Trusted Codex/Claude hooks and the OpenCode plugin read the **full live design constraints content for each turn** and include it in agent context. Every captured prompt stores `Design constraints revision` alongside its approved-learning revision. Changes should be committed/reviewed by the team before designing with them; read the Design Customization Guide in `README.md`. If the rules cannot be loaded, the agent hook blocks rather than silently proceeding without them.


## Handoff CLI

`python tools/handoff.py show` computes live handoff status from the locally merged team records.
`python tools/handoff.py record --help` creates a task update (isolated Git commit).
`python tools/handoff.py verify --help` records independent human evidence review.
`python tools/handoff.py refresh --commit --push` regenerates shared summaries after merging branches.
`python tools/handoff.py check` validates structural integrity.
