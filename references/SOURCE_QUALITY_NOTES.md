# Source Quality Notes

These notes prevent the HD design from silently converting inconsistencies into “facts”.

## UserUX-3.png

The artifact contains internal inconsistencies:

- The card title says **Patricia Márquez** while the biography heading/body says **Celia Márquez**.
- Several listed goals concern healthy eating, cooking, and going to the gym, which do not clearly support the UFROSafe safety-reporting context.

**Harness rule:** treat these elements as unresolved human-source issues. Do not use AI to rewrite the Persona in Hito 1. The team should confirm/correct the source artifact manually if needed, then update the reference board.

## Values_Canvas.png

The canvas is a human-created research/formalization artifact. Use its visible needs/pains/gains as input, but do not rewrite it with AI during Hito 1. Repetition or wording issues should be resolved by the team, not silently normalized by the agent.

## Navigation_Flow.png

The current artifact contains five top-level areas, but the course scope limits Hito 1 to one main flow plus at most two secondary flows. This harness therefore **does not treat every top-level area as equal Hito 1 scope**.

## Project context

`UFROSafe_Project_Context.md` marks several institutional/technical matters as pending validation. Do not present those as confirmed behavior. In particular: exact anonymity guarantees, official risk categories/status labels, emergency escalation, retention, authentication requirements, map exposure rules, and offline behavior.
