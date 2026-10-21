# UX Laws and Heuristics — UFROSafe Application Rules

These principles are design tools, not decoration. Each use must point to a concrete element or flow decision.

| Principle | UFROSafe application | Review question |
|---|---|---|
| **Fitts's Law** | Make the primary reporting action and frequent controls easy to acquire; use large touch targets and reachable placement. | Can a hurried user tap the critical action reliably with one hand? |
| **Hick's Law** | Reduce simultaneous choices; use progressive disclosure for category, location and evidence. | Is the user deciding only what is needed at this step? |
| **Jakob's Law** | Use familiar mobile patterns for forms, camera/location permissions, back navigation, maps and confirmation. | Does the interaction behave as users expect from mobile apps? |
| **Von Restorff Effect** | Visually distinguish the primary `Reportar casi accidente` action from secondary navigation. | Is the critical action unmistakable without making everything visually loud? |
| **Serial Position Effect** | Put the most important actions/information first and reinforce them at the end with clear confirmation/tracking. | Are the beginning and completion of the task especially clear? |
| **Peak-End Rule** | Make the confirmation/follow-up moment reassuring and useful; avoid ending with a dead “submitted” message. | Does the final state reinforce trust and show what happens next? |
| **Doherty Threshold / feedback immediacy** | Give immediate response to taps, upload/location activity, submission, and errors. | Does the user ever wonder whether the app registered an action? |
| **Tesler's Law** | Keep institutional complexity away from the reporter where the system can carry it. | Are we asking the user to know departments/processes they should not need to know? |
| **Progressive Disclosure** | Ask only essential information first; reveal detail/help when needed. | Does each screen expose only relevant complexity? |
| **Gestalt — proximity/common region** | Group privacy explanation with privacy choices; group evidence controls with their consequences. | Are related controls perceived as belonging together? |
| **Error prevention + recovery (Nielsen)** | Distinguish emergency vs near miss, confirm irreversible submission, provide actionable field/error messages. | Can users recognize, avoid and recover from mistakes? |
| **Visibility of system status (Nielsen)** | Show location/photo/submission progress and report status clearly. | Does the interface always communicate what is happening? |
| **User control and freedom (Nielsen)** | Allow back/edit before submit; do not force optional photo; do not trap users in login. | Can users change their mind without losing unnecessary work? |
| **Recognition over recall (Nielsen)** | Use guided risk categories, visible location context, clear examples. | Does the user avoid remembering institutional terminology? |

## Accessibility baseline

- Prefer touch targets around **44–48 dp/px-equivalent minimum** depending on the target platform.
- Maintain WCAG AA contrast for essential text and controls.
- Use readable type sizes; avoid dense microcopy.
- Do not encode risk/status only by color.
- Provide text labels for icons that may be ambiguous.
- Design visible focus/selection/error/success states.
- Avoid time pressure and unnecessary gestures.

## Evidence rule

In Figma annotations and AI logs, write the decision, not just the law name. Example:

> “Fitts: the `Reportar casi accidente` button spans the content width and sits in the lower reachable region because reporting is the dominant task and may be initiated while walking between campus buildings.”
