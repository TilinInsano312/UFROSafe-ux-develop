# UFROSafe — Design Constraints (team-approved)

**Purpose:** Mandatory design direction for AI-assisted **high-definition (HD) Figma interface iterations**. These are **project design rules**, not research findings or approved institutional policies. Read on every relevant turn, alongside `design/DESIGN_SYSTEM_RULES.md`, `design/UX_LAWS_AND_HEURISTICS.md`, the source artifacts and the reference board.

**Ownership:** The team edits this file through Git commits and pull-request review. Record why a constraint was added or changed. Do not write discovered defects here automatically: propose them through `learning/` for independent approval. Rules here cannot override course restrictions, original human-produced research, or unverified UFRO policies. When sources conflict, stop and flag the conflict.

## Mandatory visual direction

- Convey **prevention, trust, clarity, privacy and campus relevance**, rather than a generic admin/SaaS dashboard.
- For each major visual choice, cite at least one entry in `references/REFERENCE_BOARD.md` and the user need it supports. A reference is **inspiration**, not permission to copy another product.
- Establish a distinctive visual hierarchy around **Reportar casi accidente**. Make secondary navigation visibly subordinate to that action.
- Apply reusable Figma Auto Layout, components and variants, semantic tokens, consistent alignment and spacing. Follow `design/DESIGN_SYSTEM_RULES.md` for their implementation.
- Avoid decorative cards and rounded containers as the default means of grouping content. Prefer spacing, headings, proximity and well-founded separators. Follow any more precise visual direction the team approves in `references/`.

## Interaction and information hierarchy

- Keep the main flow short: show one principal action on the home screen and ask for only essential reporting information.
- Explain **anonymous versus identified** options and their limits before asking for potentially identifying data. Never assert absolute anonymity without evidence of technical/institutional validation.
- Keep photographs optional; provide clear optionality rather than a hidden skip action.
- Distinguish **near miss**, **accident**, and **emergency**. Do not represent the app as an emergency service or invent official UFRO contacts.
- Include contextual error recovery and truthful confirmation: **report received** does not mean **risk resolved**. Provide accessible progress/status feedback.
- Make category/location selections recognizable and easy to correct. Do not add extra flows beyond the human-approved Hito 1 scope.

## Design patterns and UX laws

- **Fitts:** prioritize easy-to-reach, appropriately sized touch targets for frequent and critical actions; verify target sizes at actual mobile scale.
- **Hick:** limit simultaneous choices, progressive disclosure and unnecessary steps; document trade-offs when a critical distinction (such as privacy) must remain visible.
- **Jakob:** use familiar mobile back navigation, forms, selection controls and permission explanations unless a reference-grounded usability reason justifies deviation.
- **Gestalt/proximity:** group each explanation with the control it explains; avoid visual separation between privacy options and their consequences.
- **Nielsen:** show system status, prevent errors, support recognition over recall, and allow editing/back navigation before submission.
- **Peak-End:** make confirmation useful and reassuring: what was sent, what happens next, and how to follow up when the implemented concept supports it.
- For each affected HD screen, record **observable elements** and why a law applies; listing law names without a visible consequence does not count as justification.

## Accessibility and language

- All user-facing Figma interface text must be **Spanish**; repository evidence and team documentation must be **English**.
- Aim for **44–48 px/dp-equivalent** touch targets appropriate to the chosen platform. Check actual click/touch bounds rather than visual icon size alone.
- Target **WCAG AA** contrast on text and relevant UI; verify before claiming compliance (typically 4.5:1 for normal text and 3:1 for large text).
- Keep readable typography, predictable focus/selected/error states, text labels for ambiguous icons and meaning that does not depend on color alone.
- Use short, non-punitive microcopy; do not use shaming, surveillance cues, legal guarantees or institutional procedures without evidence.

## Prohibited patterns

- Generic dashboard templates, decorative graphs or performance figures without a specific UFROSafe user task and valid data.
- Copy-pasted card grids, gratuitous gradients/glassmorphism, icons with no discernible meaning, or decorative visuals that weaken task clarity.
- Mandatory login, photo or prolonged free-text entry in the fast-reporting path unless a **human-approved scope change** requires it.
- Invented incident totals, emergency numbers, risk levels, exact resolution dates, institutional access policies, or AI accuracy claims.
- Unreviewed changes to Personas, research, Value Canvas, CJM, flow diagrams, benchmark analysis or paper Low-Fi during Hito 1.

## Evidence and acceptance checks

- **Before changing a frame:** identify target frame, corresponding approved scope screen, source evidence, reference board entry, applicable UX principle and the intended change.
- **After changing a frame:** verify `design/SCREEN_ACCEPTANCE_CRITERIA.md` and note concrete evidence, such as Figma frame URL/component name, for each relevant restriction.
- **If something fails:** fix the HD frame where permitted, record the actual defect, and propose a lesson with `tools/learning.py report`; only human-approved lessons enter `learning/APPROVED_RULES.md`.
- **AI Usage Log:** rely on the project's trusted prompt hook for automatic capture, then have a team member record the actual output and three reasoned design decisions for each AI-assisted HD artifact. Do not claim a Figma inspection or user test occurred unless it did.
- **Hito 2:** these HD usability constraints continue to apply after the human-reviewed Hito 1 checkpoint; the HAI-specific obligations remain in `hito2/`.
