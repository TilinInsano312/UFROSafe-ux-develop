# Hito 1 Scope Lock

## Primary flow — A: Reportar casi accidente

**Goal:** let a person start and finish a near-miss report quickly, with understandable privacy and clear confirmation.

Core path:

1. Entry/Home.
2. Emergency check / redirect if necessary.
3. Privacy choice.
4. Location.
5. Risk category.
6. Optional evidence / short description.
7. Review.
8. Submit.
9. Confirmation + tracking code/status path.

## Secondary flow — C: Seguimiento

**Goal:** close the trust loop by letting the reporter check what happened after submission.

Allow a code-based path for anonymous reports and a signed-in path only where supported by the existing artifact/context. Do not force login into the main reporting flow.

## Secondary flow — B: Mapa de riesgos

**Goal:** support preventive awareness of reported/aggregated risk locations without exposing reporter identity.

Final map data visibility and aggregation remain subject to institutional validation.

## Supporting but not expanded as Hito 1 flows

- D: Cuenta.
- E: Información.

They may appear as utility access points if needed for coherence, but the team should not invest equivalent screen depth in them unless scope is explicitly revised.

## Out of scope

- Emergency service replacement.
- Medical diagnosis.
- Responsibility/blame assignment.
- Disciplinary complaint management.
- General UFRO social/community platform.
- Full occupational-safety administration suite.

## Scope change rule

Any new flow requires a written change note containing:

- Why it is necessary for the problem.
- What existing flow it replaces or whether a secondary-flow slot is being changed.
- Rubric impact.
- Navigation/prototype impact.
