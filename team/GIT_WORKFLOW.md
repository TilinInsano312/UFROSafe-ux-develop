# Team Git Workflow — UFROSafe

Each member clones the Git repo, configures a unique Git identity, creates a `ux/<member>-<scope>` feature branch, and runs `git push -u origin HEAD` once. These prerequisites allow project-scoped Codex and Claude Code `UserPromptSubmit` hooks and the OpenCode `chat.message` plugin to **automatically record every submitted textual turn** and commit only its own file in `ai_log/entries/`; the hook also attempts to push the member's feature branch. See `team/AUTOMATIC_PROMPT_LOGGING.md`.

The `git commit` created by the logging hook happens immediately before the model acts, and therefore always starts as a **draft**. Human review later documents resulting Figma changes, UX laws, the three decisions required for each assisted HD artifact, and creates a separate review commit via `review-log`. Keep all Figma changes and other work in separate commits/PRs. Never force-push over collaborators.

Each teammate must trust/enable both project-level agent hooks as applicable. The `python tools/harness.py install-hooks` command configures separate Git validation hooks; it does not automatically capture prompts. Push can fail because an upstream or credentials are missing, because the member is offline, or because of remote branch protections. In these cases the prompt has a local commit **only**, and the hook reports this truthfully. Automatic pushes from `main`, `master` and `develop` are intentionally skipped.

No one should recreate another teammate's prompt log. Unique filenames minimize merge conflicts. Use PRs to bring reviewed branch changes into the shared branch. Hito 1 is active until the entire human-reviewed baseline/rubric is checkpointed and `activate-hito2` is explicitly executed.
