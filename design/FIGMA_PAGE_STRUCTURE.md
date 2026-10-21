# Required Figma Page Structure

## `00_References`
Project artifacts + competitive/visual references with annotations.

## `01_Source_Context`
A concise, **non-generative** index of the team's human source artifacts and confirmed/pending project constraints. Do not fabricate research.

## `02_Design_Principles`
Project-specific principles derived from sources, with rationale and UX-law links.

## `03_Foundations_Components`
Variables, text styles, spacing, color roles, icons, components, variants, states.

## `04_Main_Flow_Report`
All main flow HD frames in order, including emergency branch and confirmation.

## `05_Secondary_Tracking`
Anonymous code path and any supported identified path.

## `06_Secondary_Risk_Map`
Map, detail, filters, privacy-safe representation.

## `07_States_Errors_Accessibility`
Error, empty, loading, success, permission and accessibility demonstrations.

## `08_Clickable_Prototype`
Clean prototype-ready duplicates/instances, no design-board clutter.

## `09_Rubric_Review`
Evidence matrix: rubric criterion → Figma/source/log location.

### Frame annotation convention

Place a small annotation outside each final screen after checking `design/DESIGN_CONSTRAINTS.md`:

- `Source:` artifact(s) that justify the screen.
- `Law/heuristic:` specific principle(s) used.
- `Constraint:` section/rule in `design/DESIGN_CONSTRAINTS.md`, observed effect and human review status.
- `Decision:` why this layout/interaction exists.
- `Open:` unresolved institutional/technical issue, if any.

## Hito 2 stage control

Do not create the Hito 2 extension pages while `active_milestone: hito1`. When Hito 1 passes a human-reviewed Git checkpoint and `activate-hito2` is committed, preserve a named Figma version of the Hito 1 baseline and follow `hito2/FIGMA_EXTENSION.md` for pages `10`–`17`. Keep the earlier reference board and versioned Hito 1 screens available as review evidence.
