# UI consistency audit: footer navigation, buttons and text (HD) — findings and remediation plan

- **Date:** 2026-12-16
- **Trigger:** A team member relayed two reported defects: (1) footer menus not standardized ("black and white"), (2) inconsistencies in buttons and text.
- **AI log:** AI-20261216T230231Z-c7aeeff6c8df (Claude Code). The audit was **read-only**: no Figma node was changed.
- **Method:** Figma Plugin API inventory of every 390×844 HD frame on pages 04–08 (component, variant, fill, icon, text style, font size), plus screenshots of H00, A08, B02, C01, C02, C03, C04, E00 (page 08) and Lo FI "01 Inicio". Structural checks do not replace a human visual review.
- **Status:** Proposal. Nothing here is a team decision until a human accepts it.

## 1. Footer navigation

| ID | Finding | Evidence |
|---|---|---|
| N1 | Two different bottom-nav designs exist in the file. **Lo FI** uses a white full-width bar with 4 tabs in the order Inicio · Mapa · Seguimiento · Cuenta. **HD** uses a dark navy floating pill (`UFROSafe v2/BottomNav` 110:343, fill `#1b2430`) with 3 tabs in a different order, Inicio · Seguimiento · Mapa. Within HD, all 27 nav instances use the same component and fill. | Lo FI `Bottom nav` 213:1002; HD 110:343 |
| N2 | **HD screens at the same level show different footers.** Some have the dark nav and others a light footer of buttons over sand, and there is no rule behind it. Detail screens: C02/C03 keep the nav, but B02 "Detalle de la zona" hides it. Empty/error screens: B04 keeps the nav, but C04, X02 and X03 hide it. This is most likely the "black and white footer" that was reported. | Page 08: 53:1711 C02, 53:1732 C03, 53:1804 B02, 53:1863 B04, 53:1760 C04, 53:1904 X02, 53:1920 X03 |
| N3 | Footer layouts are assembled by hand in each frame's `Acciones` frame, with four heights: 68 (1 button), 132 (2 buttons), 92 (nav), 172 (button + nav). No component holds them, so they drift. | `Acciones` frames, all HD pages |

## 2. Buttons

| ID | Finding | Evidence |
|---|---|---|
| B1 | **The same label carries different icons.** "Volver al inicio" has a house icon in E00 and no icon in A08, C04 and X03. Secondary buttons mix icon and no-icon with no rule. With icon: Volver al mapa, Consultar otro código, Usar mi ubicación, Quitar filtro, Borrar y volver a escribir. Without icon: Volver, Cambiar opción, Cambiar lugar, Mejor sin identificarme, Restablecer, Volver a revisar. | `UFROSafe v2/Button` property `Mostrar ícono` |
| B2 | **The same action has different labels.** "Aplicar" (B03) vs "Aplicar filtros" (B03S/SG/SO). "Quitar filtro" (B04, B01F) vs "Restablecer" (B03S*). "Corregir código" (C04) vs "Borrar y volver a escribir" (C01E). A generic "Volver" button duplicates the AppBar back button in A03D, A05P and X02. | Button text |
| B3 | **IconButton fills differ for the same role.** The copy-code button is sand `#ece5db` in A08 and white `#ffffff` in C03/C03.2–C03.5. The back button is tinted `#eaf2f9`. Editar/Filtrar are white. | `UFROSafe v2/IconButton` 110:88 instances |
| B4 | **The tracking code is shown two ways.** A08 uses the `CodeBlock` component (28 px bold, card). C03.x use an ad-hoc row (20 px, unstyled). *Defect introduced by AI in AI-20261216T215339Z-3c26d0636db7.* | 53:1626 A08 vs 53:1732 C03 |

## 3. Text

| ID | Finding | Evidence |
|---|---|---|
| T1 | **Unstyled, off-scale text.** `StatusHeader` (24 texts) and `StatusStep` (6 texts) have no text style, and the C03.x code row ("Código de seguimiento", code, "Progreso del reporte", "Se asignará al recibirlo") has none either. They use sizes 13, 15 and 20, which are outside the 12/14/16/18/24/28/30 scale. Every other HD text uses one of the 10 `UFROSafe/*` styles. *Defect introduced by AI in AI-20261216T215339Z-3c26d0636db7.* | 315:4728, 315:4788; C03.x frames on pages 05 and 08 |
| T2 | **Headings for the same kind of screen use different levels.** The empty state B04 "Sin reportes con este filtro" uses Heading 18. The error states C04, X01, X02 and X03 use Title 24. | Text styles |
| T3 | **The account concept contradicts the screens.** The C01/C01F/C01E tile reads "Reportes asociados a tu cuenta", but HD has no account or login. C02 says "Aquí ves los reportes hechos con tu identidad". | C01 tiles vs C02 note |
| T4 | **State names don't match.** C02 rows say "En revisión" and "No reparado", while the state screens say "En revisión por Prevención" and "Revisado sin reparación". The C02 row for "Acción asignada" wraps to two lines (row height 100 vs 80). | 53:1711 C02 |
| T5 | **The emergency question has two wordings,** and neither matches the copy guideline. H00 says "¿Alguien herido o en peligro?" and A00 says "¿Alguien está herido o en peligro?". `design/COPY_GUIDELINES_ES.md` prefers "¿Hay una emergencia o alguien lesionado?". | H00 OptionTile, A00 title |
| T6 | **Past steps use present-tense progress text.** Past steps of the timeline repeat the present-progressive "Registrando tu reporte y ubicación..." (the user's exact text). | StatusStep Done |

## 4. Remediation plan

### Phase 0: team decisions (human, before any Figma change)

1. **D1 nav-visibility rule (proposed):**
   - Show the dark nav on tab roots and their read-only children: H00, C01*, C02, C03*, C04, X02, B01*, B02, B04, X03.
   - Hide it inside tasks that end in a commit action: report flow A00–A08 and X01, filters B03*, and emergency E00.
   - Under this rule, B02, C04, X02 and X03 gain the nav.
2. **D2 tab order:** keep the HD order (Inicio · Seguimiento · Mapa) or align to the Lo-Fi order (Inicio · Mapa · Seguimiento). Cuenta stays out of scope (audit item 13).
3. **D3 button-icon rule (proposed):**
   - Primary buttons always carry an icon.
   - Secondary buttons carry an icon only when it disambiguates the destination (map, search, house).
   - The same label always gets the same icon.
4. **D4 label glossary (proposed):**
   - "Aplicar filtros" everywhere.
   - "Quitar filtros" for both reset and remove.
   - "Corregir código" for both code-recovery actions.
   - Remove generic "Volver" buttons where the AppBar back button already exists, or rename them to their destination.
5. **D5 wording:**
   - One emergency question for H00 and A00.
   - Short state labels for lists vs full names on the state screens, or full names everywhere.
   - "Reportes hechos con tu identidad" instead of "cuenta".
   - Past-tense text for Done steps (needs the team's approval, since it changes text the user supplied).

### Phase 1: foundations (page 03_Foundations_Components)

- Apply `UFROSafe/*` text styles to every text in `StatusHeader` and `StatusStep` (fixes T1). Map 15→BodyStrong 16, 13→Small 14, 12→Caption, 18→Heading. Then check the variants still fit 358 px.
- Add a `Compact` variant to `CodeBlock` (Label + Code + copy IconButton) and use it in A08 and C03.x (fixes B4).
- Create `UFROSafe v2/Footer` with variants `Nav`, `1 action`, `2 actions`, `Action + Nav`. It wraps Button/BottomNav and the 48 px bottom safe area (fixes N3).
- Add a `Tone` variant to `IconButton` (`Tinted` for back, `Plain` for in-content actions). Set every copy button to `Plain` (fixes B3).

### Phase 2: HD screens (pages 04–07)

- Replace each `Acciones` frame with the matching `Footer` variant, then apply D1 (N2).
- Apply D3/D4 to button icons and labels (B1, B2).
- B04 empty-state heading → Title 24, or document why empty ≠ error (T2).
- Apply the D5 texts to C01 tiles, C02 rows (and row heights) and H00/A00 (T3–T5).
- Update each affected HD rationale note with the observable change and the UX law (Jakob: consistent navigation; Nielsen #4 consistency and standards).

### Phase 3: prototype (page 08)

- Mirror the Phase 2 changes on the page-08 copies.
- Wire the reactions of the new nav instances (B02, C04, X02, X03) the same way as the existing nav.
- Re-run the link map: no missing destinations, back actions still use BACK.

### Phase 4: verification and records

- Scripted checks:
  - 0 unstyled texts and 0 off-scale sizes in HD frames.
  - One fill per IconButton tone.
  - The same label always has the same icon.
  - No overlaps.
  - Bottom slack of at least 48 px.
- Screenshot every changed frame. Check WCAG AA contrast of the nav on sand and of button labels.
- A human plays the prototype in presentation mode.
- Record a handoff. Propose a lesson for T1/B4 with `tools/learning.py report` ("new components must use existing text styles and type scale"); a different human approves it.

## 5. Execution record (AI-20261216T234019Z-c144c8c6626d)

The team member's decisions, given in the prompt:

- **D1:** apply the proposed nav-visibility rule.
- **D2:** not addressed, so the HD tab order is kept.
- **D3:** icons are fine, so no icon was changed.
- **D4:** remove redundant information from button labels when the screen title or visible UI already says it.
- **D5:** state names must match. The emergency question follows `COPY_GUIDELINES_ES.md`. The extra state is named «No reparado» with «Tu caso no fue reparado por diversos motivos.», taken from the teammate's manual edit on page 08 and chosen explicitly by the team member.

Applied in Figma:

- **Components (page 03):**
  - `IconButton` is now a variant set `Tone=Plain|Tinted` (345:5402). All 110 instances were mapped by their former fill.
  - `CodeBlock` is now a set `Size=Default|Compact` with `Mostrar copiar` (345:5551). It replaces the ad-hoc C03.x code row.
  - `StatusHeader` and `StatusStep` use `UFROSafe/*` text styles (0 unstyled texts remain). The step connector now stretches.
  - New `UFROSafe v2/Footer` set with variants Navegación, Acción + navegación, 1 acción and 2 acciones (345:5712), in frame «Componentes v4 · Footer».
- **Screens (pages 04–08):**
  - Every `Acciones` frame was replaced by a Footer instance.
  - The nav was added to B02, C04, X02 and X03.
  - Buttons that duplicated visible navigation were removed: B02 «Volver al mapa», C04 «Volver al inicio», X02 «Volver», X03 «Volver al inicio».
  - Labels shortened: Continuar con mi identidad→Continuar, Confirmar lugar→Confirmar, Cambiar lugar→Cambiar, Enviar reporte→Enviar, Corregir código→Corregir, Aplicar filtros→Aplicar.
  - C02 rows show the full state names.
  - The C01 tiles read «Reportes hechos con tu identidad».
  - H00 and A00 use «¿Hay una emergencia o alguien lesionado?». The H00 tile detail is now «Busca ayuda ahora».
  - The B04 heading uses Title 24.
- **Prototype (page 08):**
  - Reactions were copied onto the new footer buttons and tabs.
  - The new navs link Inicio→H00, Seguimiento→C01 and Mapa→B01.
  - Link map: 193 navigations, 0 missing destinations.
- **Checks:**
  - 0 unstyled and 0 off-scale texts in HD frames.
  - All HD content fits; the tightest is C03.2 on page 05 with 8 px of slack.
  - One overlap from the previous turn was fixed (E00 rationale over A03S).
  - Screenshots reviewed: H00, A00, A03S, A08, C02, C03.2, C03.5, C04, B02, X02, X03, and the new component sets.
  - **Not done:** presentation-mode playthrough.
- **Still open:**
  - T6 (past-tense Done-step text) is unchanged.
  - On page 08 the teammate blanked the «Siguiente» lines of the C03.x headers; page 05 still shows them.
  - Lo FI is untouched.

### Out of scope

- The **Lo FI** page is the team's Low-Fi artifact. AI must not modify it during Hito 1. N1 is reported for the team's awareness only.
