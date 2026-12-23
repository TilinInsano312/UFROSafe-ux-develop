# Automatic Prompt Logging — Codex + Claude Code + OpenCode

## Principle

**Codex and Claude Code use `UserPromptSubmit`; OpenCode uses `chat.message`. Submitted textual prompt events received by the installed hook/plugin are recorded before the agent processes them.** This includes ordinary user messages, corrections, and follow-ups. Claude Code may also submit scheduled or agent-origin turns; the record labels the origin as unverified instead of falsely attributing every hook event to a human. The exact content of textual prompts is stored; attached images and files are referenced only insofar as their information appears in the textual `prompt` field. The hook cannot intercept separate conversations in browser ChatGPT, the Figma app, or unsupported installations.

## Installation (required for each teammate)

1. Unpack this harness into the **root of the team's Git repository** (not into a nested directory), then commit `.codex/hooks.json`, `.claude/settings.json`, `.opencode/plugins/ufrosafe-auto-log.js`, `opencode.json`, `tools/prompt_hook.py`, `AGENTS.md`, `CLAUDE.md`, and supporting files. Install Python 3.11+ and Git.
2. Clone the repository or pull its latest changes. Configure `git config user.name 'Full Name'` and `git config user.email 'member@example.com'` in each clone. Do not hardcode a specific teammate's name in shared files.
3. Create a **personal feature branch**: `git switch -c ux/<member>-hd` and establish an upstream once: `git push -u origin HEAD`. Ensure `origin` allows the team to push to feature branches.
4. **Codex**: start Codex from the trusted Git repository. In `/hooks` inspect and trust the project `UserPromptSubmit` hook. Project-level hooks are skipped in untrusted repositories, and hook definitions require separate trust. Restart Codex after changing hook configuration.
5. **Claude Code**: start Claude Code from the trusted repository, accept its project-level hook/settings trust prompts, and inspect the settings or `/hooks` menu if the hook is not running. Claude reads `.claude/settings.json`; its agent behavior is also guided by `CLAUDE.md`.
6. **OpenCode**: review the repository `.opencode/plugins/ufrosafe-auto-log.js` and run OpenCode from the project root. OpenCode loads project plugins automatically at startup. `opencode.json` loads UX/design/learning instructions in addition to `AGENTS.md`; restart OpenCode after installing the plugin. The plugin calls Python 3.11+ and Git. On Windows it defaults to `py -3`, or set `UX_HARNESS_PYTHON` to the Python executable path.
7. `python tools/harness.py install-hooks` is **optional** Git validation (pre-commit / pre-push) and is different from the AI message hooks. Every teammate should install these as well for local validation, but they do **not** capture messages themselves.
8. In a fresh Codex / Claude Code / OpenCode session, send a harmless test message. Check `ai_log/entries/AI-*.md`, `git log -1 --oneline` and `git status`; check `git push` success or the hook warning. Do not infer that the hook ran merely from its config file existing.

**Windows:** Codex has a `commandWindows` override using `py -3` and repository-root discovery. Claude Code uses a direct `python3` command with `args`; if your Windows installation lacks `python3`, change the executable to a working Python 3.11+ launcher (for example `python`) after informing the team. Test the hook on every workstation before relying on it. Codex may require changed hook definitions to be trusted again.

## What happens on each prompt

`user prompt` → `UserPromptSubmit hook` (Codex/Claude) or `chat.message` plugin (OpenCode) → secret-pattern check → entry `ai_log/entries/AI-<time>-<random>.md` → isolated commit → best-effort `git push` to the current branch → agent processes the prompt → later human classification and review.

- Logs are written **per prompt event**, not one huge shared text file. Each file has a unique random suffix to reduce merge conflicts.
- A Codex/OpenCode session + message/turn ID prevents repeated entry creation for that exact agent event if the hook is registered twice. Claude Code generally has no `turn_id`, so duplicate hook installation may produce duplicate logs: use one project-level handler.
- The commit contains **only the new log entry**, not other staged/uncommitted work. Local concurrent hooks serialize Git operations using a transient lock.
- `UX_HARNESS_AUTO_PUSH=1` (default) attempts to push. `UX_HARNESS_AUTO_PUSH=0` commits but skips push. Push is **not guaranteed**: offline mode, missing upstream, no credentials, branch rules, or diverged branches can block it. The hook reports the actual status and preserves local logs.
- Automatic pushes of `main`, `master` and `develop` are skipped; work on personal branches and merge via reviewed pull requests. Some teams may prefer disabling auto-push until they have configured access.
- If a prompt cannot be saved or committed, the hook/plugin **blocks that prompt** on supported clients to avoid silently using an unlogged request. If push fails after a successful local commit, the prompt proceeds with an explicit LOCAL ONLY warning, and the teammate must resolve and push.
- The hook refuses a prompt that matches common credential/private-key patterns. This is an incomplete safeguard; **do not put secrets, personal participant information or confidential interviews in a Git-tracked prompt**. Configure repository visibility accordingly. Avoid allowing AI to echo confidential data in outputs.

## Human triage

Each automatically captured entry begins with `Purpose: pending-classification`, `Review state: Draft`, and the submitted raw prompt. This avoids inventing Figma changes, assistance scope, and decisions.

**Deleting entries is allowed.** A team member (or an agent acting on their request) may delete any `ai_log/entries/AI-*.md` file and its commit instead of triaging it — e.g. `git rm`, `git reset`, `git rebase`, `git commit --amend`, and `git push --force-with-lease` on their own branch.

**UX HD artifact / design-assisted prompt:** a team member edits its Markdown metadata to `Purpose: hd-interface-iteration` (Hito 1), fills in the real Figma frame URL, output, references, disposition and at least **three evidenced decisions**. Check the four final checklist boxes once truly complete. Then run:

```sh
python tools/harness.py review-log --id AI-... --push
```

For Hito 2, classify a UI/AI-design prompt as `hito2-ai-feature-design`, or a permitted evaluation-assistance prompt as `hito2-evaluation-assistance`. The Hito 2 HAI audit of the *product's own AI feature* is separate from this use-of-tools log.

**Administrative / no-artefact prompt:** for a genuinely logistical question with no UX artefact assistance, a human can mark it as reviewed using:

```sh
python tools/harness.py triage-nonartifact --id AI-... \
  --reason 'I only asked for the current Git branch status; no UX artefact was designed.' --push
```

**Important:** You may **not** use non-artifact triage to conceal AI-supported Persona creation, interviews, UX research, Canvas, CJM, flow diagrams, Low-Fi or benchmark analysis during Hito 1. Such use would violate the academic course rules. A captured prompt is a record, not automatic permission to perform the requested work.

## Team workflow and remote synchronization

- Work one feature branch per person; avoid direct shared-branch pushes. Pull/rebase or merge through PRs according to the team's Git policy.
- Git authorship comes from local Git config (`user.name`), optionally `UX_HARNESS_AUTHOR` for display. Use separate Git identities where appropriate.
- Reviewers should inspect `ai_log/entries/`, link each actual Figma modification to its prompt(s), and inspect decision quality; a recorded prompt **alone** does not satisfy the Hito 1 AI Usage Log rubric.
- After any failed automatic push, verify `git log`, `git status`, and push the feature branch when it is safe. Rewriting or force-pushing your own branch (for example to drop log commits) is allowed.
- Run `python tools/harness.py audit --mode working` often, and `python tools/harness.py audit --mode release` if the team wants an optional Hito 1 checkpoint.

## Official hook sources

- [Codex hooks — UserPromptSubmit](https://learn.chatgpt.com/docs/hooks)
- [Claude Code hooks — UserPromptSubmit](https://code.claude.com/docs/en/hooks)

All three clients evolve over time; verify current hook/plugin support, local permissions and runtime behavior during setup. Automated tests simulate the Codex/Claude events and execute the OpenCode JavaScript plugin against a local fake Git remote, **not** a live authenticated Codex/Claude/OpenCode/Figma session.

**Local diagnostics:** `python tools/harness.py doctor` checks that the three project hook/plugin configurations, Git author and tracked upstream are present. This does **not** replace a real smoke test or verify whether a user has trusted the hooks in Codex/Claude Code/OpenCode.

## Learned rules on each new agent prompt

After the automatic AI Log commit, the hook attaches **approved lessons for the active milestone** to the agent context and records their digest (`Approved lessons revision`) in the prompt log. Full approved instructions are in `learning/APPROVED_RULES.md` and must be read by the agent before design work. A correction prompt is recorded as usual, but **does not automatically become a new rule**; the agent/team should file an evidence-backed proposal using `tools/learning.py report`, and a different human member must approve it. Review/merge approved lessons in Git so each teammate's working branch receives them; unmerged approvals on one branch cannot teach teammates on other branches.

## Team design constraints on every turn

Besides approved lessons, the trusted Codex and Claude Code prompt hooks and the OpenCode plugin read `design/DESIGN_CONSTRAINTS.md` and injects the **current full text** in its agent context. It records the short `Design constraints revision` SHA-256 in each automatic AI Log entry. Missing or malformed mandatory rules block the turn. This does **not** inspect or certify the actual Figma screens: the designer and human reviewer must follow `design/SCREEN_ACCEPTANCE_CRITERIA.md`. Edit project design rules through PR review, not `learning/APPROVED_RULES.md`; see the Design Customization Guide in the repository root `README.md`.

## OpenCode-specific notes

OpenCode's project plugin is loaded from `.opencode/plugins/ufrosafe-auto-log.js` on startup; unlike Claude/Codex, it **does not use `UserPromptSubmit`**. Its `chat.message` hook extracts original textual parts, delegates security checks and Git operations to the common `tools/prompt_hook.py --client opencode` executable, and appends updated design constraints and approved learning rules **after** saving the exact original text. No OpenCode-specific Git log format is introduced. `opencode.json` explicitly loads the team UX reference files alongside `AGENTS.md`.

**Verifying OpenCode:** `python tools/harness.py doctor` only checks that files are present, not that the plugin was actually loaded. Start OpenCode from the repo root, send a harmless new message, and ensure `ai_log/entries/` includes an entry with `Tool/model: opencode`. Confirm its commit and push. If the plugin rejects a prompt, review the error in OpenCode; do not bypass it silently.

**Compatibility note:** OpenCode plugins and hook interfaces may change across releases. The bundled plugin targets the `chat.message` hook available in OpenCode's plugin API. Live runtime compatibility must be verified on each collaborator's installed OpenCode version. Project plugins execute code, so only load them from a trusted team repository.
