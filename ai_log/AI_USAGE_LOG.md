# AI Usage Log — Team Index

**Authoritative record:** [`entries/`](entries/) contains one committed file for **every UX-related AI prompt**. Entries have globally unique time-and-random IDs (not shared incremental counters); parallel branches therefore do not compete to edit a single append-only table. Never edit this page to append individual prompts: this is deliberate to avoid Git merge conflicts.

To view the current live index, run `python tools/harness.py list-logs`. To export a Markdown index for presentation or rubric review, run `python tools/harness.py list-logs --output .generated/AI_USAGE_LOG.md` (the generated file is excluded from Git). **The committed source of truth remains every individual entry**, with author, exact prompt, milestone, Figma frame, output, disposition, and at least three human decisions per assisted artifact.

A new entry is first committed in **Draft** before sending the prompt to the AI/Figma agent. After review, the same file is completed and committed again with **Reviewed** status. Thus the log shows both the original prompt and what the team actually adopted. To release Hito 1, no entries may remain Draft.

Repository records are written in **English**. Figma UI text is in **Spanish**.
