# Team Git Workflow — UFROSafe

Each member clones the Git repo, configures a unique Git identity, creates a `ux/<member>-<scope>` feature branch, and runs `git push -u origin HEAD` once. These prerequisites allow project-scoped Codex and Claude Code `UserPromptSubmit` hooks and the OpenCode `chat.message` plugin to **automatically record every submitted textual turn** and commit only its own file in `ai_log/entries/`; the hook also attempts to push the member's feature branch. See `team/AUTOMATIC_PROMPT_LOGGING.md`.

The `git commit` created by the logging hook happens immediately before the model acts, and therefore always starts as a **draft**. Human review later documents resulting Figma changes, UX laws, the three decisions required for each assisted HD artifact, and creates a separate review commit via `review-log`. Keep all Figma changes and other work in separate commits/PRs. Never force-push over collaborators.

Each teammate must trust/enable both project-level agent hooks as applicable. The `python tools/harness.py install-hooks` command configures separate Git validation hooks; it does not automatically capture prompts. Push can fail because an upstream or credentials are missing, because the member is offline, or because of remote branch protections. In these cases the prompt has a local commit **only**, and the hook reports this truthfully. Automatic pushes from `main`, `master` and `develop` are intentionally skipped.

No one should recreate another teammate's prompt log. Unique filenames minimize merge conflicts. Use PRs to bring reviewed branch changes into the shared branch. Hito 1 is active until the entire human-reviewed baseline/rubric is checkpointed and `activate-hito2` is explicitly executed.

## Running CI after the team starts using AI

Never delete actual `ai_log/entries/AI-*.md` files because a test fails. Unit and integration tests run in **temporary cloned fixtures**, now isolated by `tests/fixture_helpers.py`, which excludes the real AI and learning records only in the test copy. The GitHub Action still runs `tools/harness.py audit --mode working` against the real repository; this is intentional. A genuine malformed record should be reviewed or triaged rather than ignored.

## Handoff commits and collaboration

Use `python tools/handoff.py show` when beginning work on a synced branch. After a real change, `handoff.py record` creates an append-only `handoff/sessions/HO-*.json` task update and commits **only that record**. `handoff.py verify` produces a distinct `handoff/reviews/RV-*.json` commit after a different team member inspects real evidence. Both accept `--push` on a personal branch; a failed push is not shared progress.

Do not make every teammate rewrite four shared progress files after each prompt: merge the immutable entries via PRs first, then one coordinator runs `handoff.py refresh --commit [--push]` on a feature branch and merges the regenerated snapshots. A live `handoff.py show` recomputes the locally available state without waiting for the snapshots. Resolve conflicting task descriptions during review rather than relying exclusively on dates. Never delete authentic team entries to make tests pass.
