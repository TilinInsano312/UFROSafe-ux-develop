# Handoff — Cross-agent progress and task continuity

**Purpose:** preserve what was **actually reported, evidenced, independently reviewed, and still pending** between sessions in Codex, Claude Code and OpenCode. Handoff is different from `ai_log/` (what was asked), `learning/` (what error-prevention rules were approved), and `context/` (domain facts and source provenance).

## Authoritative records and summaries

- `sessions/HO-*.json`: immutable, uniquely named **task update records** created after work (or while blocked). Each includes milestone, task ID, author, agent, optional agent session ID, summary, relevant AI prompt ID, evidence, status and next action. These are the source of truth and each receives its own Git commit.
- `reviews/RV-*.json`: separate independent **human evidence reviews** of an exact reported-complete entry. The reviewer cannot be its author. A verified entry does not automatically verify later updates to the same task.
- `CURRENT_HANDOFF.md`: derived, human-readable summary of the latest update, active milestone, next actions and blockers.
- `PROGRESS.md`: latest state of each task (including whether evidence was reviewed).
- `TASKS.md`: planned, in-progress, blocked and reported-complete tasks.
- `DECISIONS.md`: trace of reported decisions, **not an approved source of truth**; formal institutional/team decisions belong in `context/decisions/` after approval.
- `templates/SESSION_HANDOFF.md`: optional manual handoff template for detailed human descriptions.

**Concurrent collaboration:** individual `sessions/` and `reviews/` filenames avoid collisions. The four Markdown summaries are *derived snapshots* and can lag behind another teammate's branch. Do not regenerate/commit those shared files after every prompt: the next agent calls `show`, which builds a fresh view from locally merged event files. After merging team PRs, a coordinator regenerates the four snapshots via `refresh --commit`. Merge newer branches before refreshing; if two contributors changed the same task, discuss which latest update reflects reality rather than relying on timestamps alone. `git pull` / merging is required to see another member's progress.

## Everyday workflow

Start any agent session **after syncing the team branch**:

```bash
python tools/handoff.py show
python tools/harness.py status
```

The prompt-capture hook additionally injects a short handoff status at each captured turn. OpenCode also loads these rules from its project instructions. Hooks cannot confirm external Figma changes.

After **one real task update**, use the same task ID across later iterations, and record evidence. Example (replace all sample identifiers and URLs with real values):

```bash
python tools/handoff.py record \
  --task-id UX-HD-01 --title "Reporting home screen" \
  --state in-progress --summary "Created the base reporting layout; reviewing its hierarchy" \
  --agent codex --author "Teammate A" --session-id "local-session-id" \
  --next-action "Inspect primary CTA hierarchy in Figma" --push
```

After the agent **actually finishes** the change, capture the **real** ID from `ai_log/entries/` and verified Figma link. A completed report without evidence is rejected; agent-completed work also requires an existing `--ai-log`:

```bash
python tools/handoff.py record \
  --task-id UX-HD-01 --title "Reporting home screen" \
  --state reported-complete \
  --summary "Applied the approved reporting CTA layout and connected prototype navigation" \
  --agent codex --author "Teammate A" --ai-log AI-REAL-ENTRY-ID \
  --figma-url "https://www.figma.com/design/REAL_FILE_ID/..." \
  --next-action "Ask an independent teammate to check the live screen" --push
```

The command commits only this new task record and attempts push *only if requested and on a personal feature branch*. Failed push means **LOCAL ONLY**, not shared progress. Do not run this command as a blind post-prompt hook: an agent receiving a prompt has not necessarily done the task.

A **different person** opens the actual evidence and then marks the specific completed entry human-reviewed:

```bash
python tools/handoff.py verify --id HO-REAL-ENTRY-ID \
  --reviewer "Teammate B" --note "Checked CTA, privacy order and linked prototype screens" \
  --confirm-evidence-reviewed --confirm-figma-reviewed --push
```

After a PR has merged team records and reviews, the coordinator regenerates shared summaries:

```bash
python tools/handoff.py refresh --commit --push
python tools/handoff.py check
python tools/harness.py audit --mode working
```

If no remote upstream or commit authorization exists, the command will surface an error and retain the generated local file; reconcile Git before assuming the team has access. Human-only design contributions use `--agent human` and have no AI-log requirement.

## Scope, provenance and safety

1. Every report is a statement by its author; an AI-generated summary is **not proof** that the Figma action happened. `reported-complete` without separate review is explicitly labeled **Awaiting human review**.
2. Do not treat Handoff as course UX Research; Hito 1 personas/Canvas/CJM/low-fi remain human authored. Avoid prompts that generate prohibited Hito 1 deliverables. Keep repository documentation in English, Figma UI in Spanish.
3. Handoff does **not** unlock Hito 2. Only the pre-existing human Hito 1 rubric checkpoint and `activate-hito2` can do that. The Hito 1 handoff remains in Git for the Hito 2 baseline.
4. Store no secrets, identifiable research participants, private credentials or unapproved institutional claims. Handoff entries are committed to a shared repository.
5. Git stores descriptions and links, **not Figma revision snapshots**. Create a named Figma version for the Hito 1 baseline, and preserve its link. Never claim to have verified Figma using this CLI.
6. Run `python tools/handoff.py check` to validate record format and links. It cannot verify actual visual quality or that somebody truly clicked through Figma.
