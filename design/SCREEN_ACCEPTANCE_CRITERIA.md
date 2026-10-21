# Screen Acceptance Criteria

A screen is not “HD complete” until the following can be answered.

## Design constraints verification (human Figma review)

For each HD frame, reference `design/DESIGN_CONSTRAINTS.md` and record these in the Figma annotation/AI usage review:

- Constraint (section/precise rule) and the actual screen/component observed.
- Corresponding source and reference in `references/REFERENCE_BOARD.md`.
- Applicable UX law **and visible effect** (not only the law's name).
- Pass / needs correction / justified exception, including screenshot or frame URL and reviewer.
- Exception handling: escalate any conflict with the course requirements, human research, or pending institutional facts; do not waive these limits automatically.

The CLI checks that the instructions exist and are loaded by agents, **not whether Figma satisfies them**.

## Traceability

- Which human source/context justifies this screen?
- Which scope item/frame ID does it satisfy?
- Which AI log entry covers its AI-assisted iteration?

## Task clarity

- Is the primary task obvious within a few seconds?
- Is there only one dominant action where one is needed?
- Are secondary actions visually quieter?

## Content

- Is UI copy in Spanish?
- Is the wording preventive and non-punitive?
- Are unvalidated institutional claims avoided?

## Interaction

- Are tap targets adequate?
- Are controls familiar and consistently placed?
- Can the user go back/edit before submitting?
- Is optional evidence clearly optional?

## Feedback and states

- Does the user get immediate feedback after an action?
- Are error/recovery states defined?
- Is success/confirmation explicit?
- If a feature is pending validation (offline, exact anonymity, status), is it not falsely presented as guaranteed?

## Accessibility

- Contrast is adequate.
- Status is not conveyed by color alone.
- Text remains readable at mobile size.
- Icons with ambiguous meaning have labels.
- Focus/selection/error states are visually distinct.

## Visual specificity

- Can at least one visual or interaction decision be traced to UFROSafe-specific references/context?
- Would the screen still look identical if the app were renamed to an unrelated generic service? If yes, refine the visual identity/rationale.
