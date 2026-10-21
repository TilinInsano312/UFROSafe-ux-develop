# UFROSafe HD Design System Rules

## 1. Visual identity must be earned from references

Do not invent a generic blue safety app and call it finished. Establish the visual direction from the reference board and existing UFROSafe assets.

The system should communicate:

- Prevention, not punishment.
- Trust and privacy.
- Campus/institutional context.
- Fast action.
- Calm seriousness rather than alarmist fear.

## 2. Token structure

Create Figma variables/styles with semantic names, not raw color names:

- `surface/base`, `surface/raised`, `surface/critical`
- `text/primary`, `text/secondary`, `text/inverse`
- `action/primary`, `action/secondary`, `action/destructive`
- `status/success`, `status/warning`, `status/error`, `status/info`
- `privacy/anonymous`, `privacy/identified`
- `border/default`, `border/focus`

Final values must come from an approved visual direction/reference page.

## 3. Component minimum

- App/top bar.
- Primary/secondary/text buttons.
- Icon button.
- Bottom navigation or chosen mobile navigation pattern.
- Radio/segmented privacy choice.
- Category selector/chips/list.
- Location selector.
- Photo/evidence control.
- Text input / short description.
- Inline help/info.
- Alert/emergency handoff.
- Status/progress indicator.
- Confirmation block.
- Tracking code block.
- Map marker/risk marker.
- Filter control.
- Empty/error/loading patterns.

## 4. Component quality

Every interactive component needs states where relevant:

- Default.
- Pressed.
- Focused.
- Selected.
- Disabled.
- Error.
- Loading.

## 5. Layout

Use Auto Layout. Keep a consistent spacing scale. Do not solve hierarchy by wrapping every section in a rounded card. Use whitespace, typography, divider/border, grouping, and color roles deliberately.

## 6. Copy

UI language is Spanish. Prefer plain, non-punitive wording.

Avoid:

- Legalistic or threatening language.
- Implying blame.
- Absolute privacy promises not technically/institutionally validated.
- Long paragraphs before the user can act.

## 7. Data realism

Never fabricate campus incident counts, trends, response times, department ownership, or risk severity. Use clearly labeled prototype/example data if a visual needs content, and keep it minimal.
