# Post-iteration Figma HD defect review (agent-assisted inspection)

Use after a **real HD iteration** before requesting human sign-off. This checklist cannot replace real Figma review, user research or testing.

- **Source fidelity:** Did UI texts/states claim anonymity, emergency service, incident status, resolution time or offline behavior not actually confirmed in `sources/product/UFROSafe_Project_Context.md`?
- **Hito and scope:** Did an agent attempt a Persona/Canvas/CJM/Low-Fi or create more than the main + two secondary scoped flows during Hito 1?
- **Visual hierarchy:** Is `Reportar casi accidente` the primary and obvious action? Any template-style ungrounded dashboard/cards?
- **UX laws:** Does each applied law have a visible rationale (e.g. Fitts for target placement/size; Hick for number of choices; Jakob for recognizable navigation)? Avoid claims of measured effect without data.
- **Trust and errors:** Is privacy explained before sensitive information? Is photography optional? Are submission status, confirmation, location and connectivity states accurate rather than fabricated?
- **Accessibility:** Text readability, touch area, contrast, icons with labels, responsive layout, action feedback and recovery states.
- **Evidence:** Can you identify the exact modified Figma frame URL, relevant source, agent prompt AI ID, observed issue and before/after change?

If a **concrete** mistake is observed, fix it and create a `tools/learning.py report` proposal with real evidence. Do not publish an approved rule without review by another team member. Do not claim that this checklist itself proves successful testing.
