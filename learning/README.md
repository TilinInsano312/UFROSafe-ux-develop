# Learning from errors — persistent team memory

This harness **does not retrain Codex or Claude models**. It learns operationally: every documented mistake can become a durable, traceable, human-approved instruction stored in Git. That instruction is loaded by the agents on future prompts and retained for Hito 2.

## Mandatory correction cycle

1. **Detect** a concrete defect in an actual Figma frame, accessibility check, source interpretation, or Hito 1 rubric audit. If it was AI-assisted, link its `AI-...` prompt entry.
2. **Record** the observed defect, precise evidence, root cause, correction, and proposed prevention via `python tools/learning.py report ...`. This auto-commits a **proposed** entry. `--push` attempts to share the author's branch.
3. **Review** the corrected Figma frame or source evidence. A **different human team member** either approves or rejects the proposal with a substantive reason, using `approve` or `reject`.
4. **Activate**: the approval command regenerates `learning/APPROVED_RULES.md` deterministically and commits the reviewed lesson plus active instruction file. Future Codex/Claude prompt hooks attach the approved instructions, and both agent instruction files tell agents to read them.
5. **Verify**: `python tools/harness.py audit --mode working` checks the lesson record and the generated file. When a future defect repeats, create another report referring to the older ID in the evidence and improve the specific rule; never erase history.

## Examples

```sh
python tools/learning.py report \
  --title 'Privacy choices buried under form fields' \
  --observed 'HD frame A02 shows personal fields before anonymity selection.' \
  --cause 'The component copied a generic form-first flow rather than UFROSafe scope.' \
  --correction 'Moved anonymous/identified choice ahead of identifiable input in Figma A02.' \
  --instruction 'For the main Hito 1 reporting flow, show privacy modes and their meaning before any personal-data field; cite the product context when changing the flow.' \
  --evidence 'Figma frame A02 before/after; sources/product/UFROSafe_Project_Context.md section 11.3' \
  --source-log AI-EXAMPLE-REPLACE-WITH-REAL-ID \
  --author 'Member A' --applies-to both --push

python tools/learning.py approve --id ERR-... \
  --reviewer 'Member B' --reason 'Verified corrected order in A02 and original source section 11.3.' --push
python tools/learning.py check
```

Only use a **real** log ID for `--source-log`; use `none` for a non-AI error. This example is **illustrative** and does not assert that A02 actually contains that defect.

## Safety and precedence

- `learning/entries/` holds proposal and approval history; `APPROVED_RULES.md` is GENERATED, **never hand-edit** it.
- Proposed/rejected entries are historical evidence, **not executable rules**.
- Lessons **cannot override** course AI limits, original human research, scope, or institutional/privacy caveats. Existing project sources win in a conflict; record the conflict and ask the team.
- The course allows AI **only** to assist HD interface iteration during Hito 1. Capturing errors here does not authorize AI-written interviews, Personas, benchmark analysis, CJMs, flow models or Low-Fi.
- A human reviewer must check any proposed rule against the existing evidence; the script validates structure and reviewer identity, but cannot prove that a person is real or the Figma issue was fixed.
- Git commits and pushes obey current feature-branch and remote access; merge learned instructions through a pull request so all teammates receive them. Commits on one contributor's branch are not automatically present in other branches.
- Do not record credentials or identifiable interview information in learning or context files.
