# Hito 1 HD v2 iteration evidence — 2026-10-25

## Outcome and limits

AI-assisted HD interface iteration of the existing UFROSafe file, requested by Vicente Salazar: clearer flow (especially Home), remove example/"prototype" text from the UI, replace text with iconography, add personality, using the team-supplied reference `references/external/Captura de pantalla 2026-10-24 193549.png`. This is an **unreviewed HD draft**, not a Hito 1 checkpoint. No research, Persona, Canvas, benchmark, CJM, navigation flow or Low-Fi was created or changed.

- Prompt logs: request `AI-20261025T000014Z-ff5f89804671` (commit 864b060, push OK) and execution "Aplica el plan" `AI-20261025T001154Z-a92cf99888c6` (commit 5b1eff9, push OK). Previous HD build: `AI-20261021T025813Z-2eb665194d6e`.
- [Open prototype (Home)](https://www.figma.com/proto/bRo8jpToOllqF5iKzCZG5N/UFROSafe?node-id=53-1180&starting-point-node-id=53%3A1180) · [Editable Home](https://www.figma.com/design/bRo8jpToOllqF5iKzCZG5N/UFROSafe?node-id=53-1180).
- All 35 prototype frames on page `08_Clickable_Prototype` were **rebuilt in place**: frame IDs, URLs and flow starting points from v1 are preserved. The v1 visuals were not kept in the file; a named Figma version was not created by the agent (the Plugin API cannot). If the team needs the v1 look for the design-evolution story, restore it from Figma version history.
- Canonical spec frames on pages 04–07 were replaced by reaction-free clones of the v2 frames (new IDs in `current/figma-hito1-state.json`); their `HD rationale / <ID>` annotations were rewritten.

## Decisions taken without explicit user confirmation

The user interrupted the clarification round and asked to apply the plan, so the recommended options were applied. **Each needs human accept/correct/reject:**

1. **Example-data disclaimers moved off-screen** (user-selected). UI no longer says "prototipo/ejemplo"; the off-screen `Prototype guide` (53:2071) and spec annotations list every example value. This is a deliberate deviation from `design/DESIGN_SYSTEM_RULES.md §7` ("clearly labeled prototype/example data") — labels now live in annotations, not in the UI.
2. **Emergency screen E00 lists public Chilean numbers** SAMU 131, Bomberos 132, Carabineros 133. They are national public numbers, not UFRO contacts; the official UFRO channel remains an open question. Team must confirm inclusion.
3. **Accent color "bandurria" orange `#C2410C`**, taken from the existing mascot asset and darkened for AA with white text (5.18:1). Used for active navigation, current step, map markers and the hero arrow — not for warning states.
4. **Bandurria as mascot** at Home (brand row) and Reporte recibido (A08), reusing asset 34:16 as component `Mascota/Bandurria` (107:198). No new illustration was drawn.
5. **Illustrative campus map** (`UFROSafe v2/CampusMap`, 110:361) labelled "Campus Andrés Bello" with three example markers on B01. It is **not** survey-accurate or official; component description and annotations say so. Follows the reviewer's decision-3 note in the v1 AI log ("Add a map from UFRO, Campus Andrés Bello"), without inventing counts, severity or reporter data.
6. **Sending auto-advances** (A07 → A08 after 1.6 s, `AFTER_TIMEOUT`). The former meta buttons "Ver confirmación de ejemplo", "Probar error de conexión" and "Probar código no encontrado" were removed; X01 and the new C04 are reachable as flow starting points 04 and 07.

## Reference use (inspiration, not copy)

Annotated card `C · Referencia externa 2026-10-24` (115:3607) on `00_References`, with image and Borrow / Avoid / Why. Original author/link of the screenshot is **not recorded** — pending from the team.

- Borrowed: warm off-white base, floating dark pill navigation with a warm active state, 44 px circular icon buttons, icon + short label option tiles, larger radii, fewer words.
- Rejected: KPI/metric tiles and revenue figures (prohibited without valid data), personal greeting/avatar (implies login), AI chat bar (Hito 2), dense status dashboards.
- Tension recorded: `DESIGN_CONSTRAINTS.md` discourages rounded containers as default grouping. Rounded shapes are used only for **interactive controls** (option tiles, fields, buttons, navigation) and system messages; content grouping on the review screen uses dividers (`SummaryRow`).

## Design system changes (page 03)

- Tokens: `color/base` → `#F6F2EC`; new `accent/brand`, `accent/brandSoft`, `surface/inverse`, `surface/sunken`, `border/subtle`, `map/*`, `radius/16|24|full`, `space/20`.
- Text styles added: `UFROSafe/Hero` (ExtraBold 30), `BodyStrong`, `Small`, `Code`.
- 34 Lucide icon components (ISC license), 24 px, stroke 2 (board 107:16). Icons are always paired with a visible text label.
- New library `Componentes v2` (110:14): Button (3 types × 5 states), OptionTile (Default/Selected/Focused/Error), Field (5 states), Stepper (5 steps), Callout (4 tones), Chip (4 tones), BottomNav (3), IconButton, AppBar, CodeBlock, HeroAction, SummaryRow, MapMarker, CampusMap.
- All 17 v1 component sets had **0 instances** after migration and were deleted.

## Screen-level changes (observable)

| Screen | Change | UX principle and visible effect |
|---|---|---|
| H00 | Removed "COMUNIDAD UFRO", "PREVENCIÓN EN CAMPUS", info card. Mascot brand row, conversational Hero title, blue `HeroAction` (megaphone + orange arrow), separate red emergency tile, floating nav with icons. | Von Restorff/Fitts: report is the only full-width high-contrast block; nav is dark and smaller. |
| A00 / E00 | Two icon tiles replace text buttons; E00 lists 131/132/133 with phone icons. | Error prevention: emergency branches before any form. |
| A01–A02I | Privacy options with eye-off / user icons; consequence inside each option; lock row "Puedes cambiar esta opción antes de enviar"; limits shown as icon rows; v1 meta note removed. | Gestalt proximity; no absolute anonymity claim. |
| A03* | Location tile with locate icon + field with pin icon; "En este prototipo, toca el campo…" and "Ej.:" removed. | User control; inline error with border + icon + text. |
| A04* | Category tiles with footprints / barrier / help icons; selection = fill + 2 px border + check. "Categorías propuestas para revisión" moved to annotation. Other categories stay tappable to correct. | Hick (3 options); not color-only. |
| A05* | "Todo es opcional" chip; camera / gallery tiles. | Optional evidence made explicit. |
| A06/A06T | Review rows with icons and 44 px pencil edit buttons, divided by lines; "PROTOTIPO · EJEMPLO" and "· ejemplo" removed. | Recognition + edit before send. |
| A07 | Spinner badge; auto-advance. | System status. |
| A08 | Mascot, "Recibido" chip, "¡Gracias por cuidar el campus!", received ≠ resolved, code `UF-24K7` with copy button. "Código de ejemplo…" removed. | Peak-End. |
| C01–C04 | Search-icon field, Primary "Consultar", "Mis reportes" tile, two-state status list (only "Recibido" asserted). "sesión de ejemplo" removed. | Visibility without invented status vocabulary. |
| B01–B04 | Illustrative map + markers, filter icon button, campus chip, icon filter tiles, empty-state message. "Este prototipo no contiene reportes reales", "Ubicaciones públicas por validar" and "Ver estructura de un detalle" removed. | Data minimization; empty ≠ no risk. |
| X01–X03 | Wi-fi-off badge, retry with icon. | Recovery, no offline claim. |

## Agent verification (structural + screenshots)

- Read-back audit on page 08 (2026-10-25): 35 screens; 141 NAVIGATE reactions + 1 AFTER_TIMEOUT; 0 missing destinations; 0 unreachable from the 7 starting points; 0 dead ends; 0 reactive targets under 44 px (one 28 px chip hotspot on B04 was found and removed); 0 UI texts matching `prototipo|ejemplo|Ej.|DEMO|simulad|por validar|validación institucional`; only Montserrat; no content overflow.
- Two self-links in B03S were rejected by Figma (Golpe/Otra tiles on B03S do nothing). Acceptable for Hito 1; flag for review.
- Agent screenshots inspected: H00, A00, A01, A02, A03E, A04S, A05, A06, A07, A08, C01, C03, B01, B04, E00, component library and icon board. A rendering defect (variable-bound overrides painted black on existing frames) was found and fixed by setting resolved raw colors; review-row pencil colors were normalized.
- Contrast (calculated, not a WCAG certification): white/blue 8.20:1; white/bandurria 5.18:1; white/night ≈15.7:1; blue/warm base 7.35:1; secondary text/warm base 5.75:1; bandurria/bandurria-soft 4.59:1; border/white 3.19:1.
- **Not done:** browser prototype player walk-through, user testing, assistive-technology testing, institutional validation, human rubric acceptance.

## Three decisions required from a human (for the AI log)

1. Accept / correct / reject moving example-data labels from the UI to annotations, and the national emergency numbers on E00.
2. Accept / correct / reject the v2 visual direction: warm base + bandurria orange accent + floating dark nav + Lucide iconography + mascot, against the reference card and UFRO identity.
3. Accept / correct / reject the flow changes: Home hierarchy, icon category tiles, auto-advancing send, removal of the "Probar…" buttons (C04/X01 via starting points), and the illustrative campus map with example markers.
