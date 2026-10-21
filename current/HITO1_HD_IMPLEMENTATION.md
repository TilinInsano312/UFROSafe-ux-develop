# Hito 1 HD implementation evidence — 2026-10-21

## Outcome and limits

Implemented in the existing UFROSafe file, not a new design file. The original **Flujo (0:1), Customer Journey Map (8:2), and Benchmark (16:2)** pages were retained. This is an **AI-assisted HD draft pending human review**, not a Hito 1 checkpoint or an institutionally approved system.

- [Open HD prototype](https://www.figma.com/proto/bRo8jpToOllqF5iKzCZG5N/UFROSafe?node-id=53-1180&starting-point-node-id=53%3A1180).
- [Open editable starting frame](https://www.figma.com/design/bRo8jpToOllqF5iKzCZG5N/UFROSafe?node-id=53-1180).
- 35 mobile screens/states at 390 × 844, 17 component sets / 59 component variants, 166 prototype component instances, 128 native prototype reactions, 52 variables and six Montserrat text styles.
- Ten new working pages; six human artifact images imported as references with original aspect ratios. Source image files were not edited.
- The connected prototype on page 08 is the interaction authority. Pages 04–07 are annotated screen specifications; their static example text does not represent all runtime variable values.
- One main reporting flow, two secondary flows (tracking/map). Account and Information remain source-only. No research, Persona, Canvas, benchmark analysis, CJM, navigation diagram or Low-Fi was generated or rewritten.

## Sources and visual decisions

Read the course boundary, supplied product context, three Persona images, Canvas, human flow/CJM/benchmark, current design constraints and approved lessons (none active). Reference Board A/C is used in per-screen annotations.

UFRO blue #005092 and Montserrat digital usage were checked against the [UFRO 2025 graphic manual](https://www.ufro.cl/wp-content/uploads/2025/09/Manual-Normas-Graficas-2025.pdf). Deep blue #003B67 and campus green #276749 are project design choices, not an assertion of official UFRO approval. The existing project bandurria asset (34:16) was reused. Material 3 library discovery was performed; the local UFROSafe library was created because its required identity, semantic tokens and Montserrat typography did not match the remote default system.

The Figma skills guided semantic variables, Auto Layout, reusable native components, state variants, layer-level validation and screenshot correction. No complete UI raster was used.

## Observable checks

- Fitts: dominant full-width 56 px report CTA; all 128 active prototype targets have both dimensions at least 44 px in the final structural read-back.
- Hick/progressive disclosure: location, category and optional evidence are separated, with five-step progress.
- Gestalt: privacy consequences are placed inside the corresponding option, before sensitive input.
- Nielsen: back/edit actions, field errors, location fallback, optional photo failure, submission failure and truthful receipt.
- Peak-End: receipt includes a visible tracking code and next action, without claiming the risk has been resolved.
- Montserrat family asserted on all prototype text. No text-font mismatches, body-child overflow, missing destinations, unreachable frames or graph dead ends were detected.
- All 35 screens are reachable from the six declared prototype starting points; error scenarios X02/X03 have their own starting points.
- Semantic color variables, spacing/radius bindings, text styles and native component instances are present.
- Contrast pairs were calculated, not merely visually estimated: white/blue ≈8.20:1, white/campus ≈6.73:1, white/warning ≈6.11:1, white/error ≈6.57:1, white/info ≈6.08:1. This is not a full WCAG certification.
- Agent screenshot inspection covered Home, privacy, category, description, photo failure, alternate category, review, receipt, tracking, map, filters and submission error, plus a reference artifact. Initial title/header sizing and source-image cropping defects were corrected and re-inspected.
- No user testing, assistive-technology testing, mobile one-handed study, institutional sign-off or human rubric acceptance is claimed.
- Native prototype reactions and variable bindings were inspected programmatically; the browser prototype player was **not** exercised end-to-end in this session.

## Prototype behavior and caveats

- Privacy, category and optional description are carried through native prototype variables. Starting a new report resets them.
- Fields load labeled example content when tapped; this is not free-text entry.
- Camera, upload, geolocation, authentication, network and submission are simulated. No real report is sent. Sending has an explicit simulated confirmation/error branch.
- The identified route explores an explicitly labeled existing-session example, not a newly invented login flow.
- Category labels are proposals pending validation. No official campus list, emergency number, response time, risk severity or incident data was invented.
- The map is an empty/privacy-safe state and a detail structure, **not a populated geographic map**. A basemap, real points and public precision policy remain dependent on verified data.
- A receipt is not resolution. There is no unconditional anonymity or automatic offline submission claim.

## Frame traceability

All listed screens have source/reference/need/heuristic/tradeoff annotations on their specification pages. Automated inspection is complete for the listed structural criteria; **human visual and academic acceptance remains pending for every frame**.

| Screen | Prototype frame | Human source / context | Observable UX decision |
|---|---|---|---|
| H00 | [Cuidemos el campus, antes del accidente.](https://www.figma.com/design/bRo8jpToOllqF5iKzCZG5N/UFROSafe?node-id=53-1180) | Flujo 5:5; CJM 8:3; Personas 1–2 | Fitts: full-width 56 px CTA; Von Restorff: one dominant action. |
| A00 | [Primero, tu seguridad](https://www.figma.com/design/bRo8jpToOllqF5iKzCZG5N/UFROSafe?node-id=53-1215) | Flujo 5:38–5:44 | Nielsen: separate emergency handoff before form. |
| E00 | [Busca ayuda inmediata](https://www.figma.com/design/bRo8jpToOllqF5iKzCZG5N/UFROSafe?node-id=53-1232) | Flujo 5:44; OPEN_QUESTIONS | Error prevention: no unverified telephone or promised response. |
| A01 | [Elige cómo reportar](https://www.figma.com/design/bRo8jpToOllqF5iKzCZG5N/UFROSafe?node-id=53-1248) | Flujo 5:47; CJM 8:3 | Gestalt: consequences beside each choice; Hick: two explicit options. |
| A02 | [Antes de continuar](https://www.figma.com/design/bRo8jpToOllqF5iKzCZG5N/UFROSafe?node-id=53-1269) | Flujo 5:58; CJM 8:3 | Nielsen: informed choice before collecting content. |
| A02I | [Reporte con identidad](https://www.figma.com/design/bRo8jpToOllqF5iKzCZG5N/UFROSafe?node-id=53-1291) | Flujo A1 identified branch; OPEN_QUESTIONS | Visibility: clearly marked simulated session. |
| A03 | [¿Dónde ocurrió?](https://www.figma.com/design/bRo8jpToOllqF5iKzCZG5N/UFROSafe?node-id=53-1312) | Flujo 5:70; Persona 1 | Jakob: familiar field; user control: manual alternative. |
| A03S | [Confirma el lugar](https://www.figma.com/design/bRo8jpToOllqF5iKzCZG5N/UFROSafe?node-id=53-1335) | Flujo 5:70 | Recognition over recall: selected place visible. |
| A03D | [Puedes escribir el lugar](https://www.figma.com/design/bRo8jpToOllqF5iKzCZG5N/UFROSafe?node-id=53-1358) | Flujo location; context permissions pending | User control: no permission trap. |
| A03E | [Falta indicar el lugar](https://www.figma.com/design/bRo8jpToOllqF5iKzCZG5N/UFROSafe?node-id=53-1379) | Flujo 5:70; HD error state | Nielsen: specific inline error, no blame. |
| A04 | [¿Qué pudo ocurrir?](https://www.figma.com/design/bRo8jpToOllqF5iKzCZG5N/UFROSafe?node-id=53-1398) | Flujo 5:79; category vocabulary pending | Hick: three proposed groups; no departmental knowledge. |
| A04S | [Caída o resbalón](https://www.figma.com/design/bRo8jpToOllqF5iKzCZG5N/UFROSafe?node-id=53-1421) | Flujo 5:79 | Selection shown with check and label, not color alone. |
| A04G | [Golpe o choque](https://www.figma.com/design/bRo8jpToOllqF5iKzCZG5N/UFROSafe?node-id=53-1441) | Flujo 5:79 | Visibility of selection; prototype scope explicit. |
| A04O | [Otra situación](https://www.figma.com/design/bRo8jpToOllqF5iKzCZG5N/UFROSafe?node-id=53-1460) | Flujo 5:79 | Visible selection and return path. |
| A05 | [Cuenta lo esencial](https://www.figma.com/design/bRo8jpToOllqF5iKzCZG5N/UFROSafe?node-id=53-1479) | Flujo 5:82; Canvas | User freedom: no photo or lengthy text required. |
| A05T | [Descripción agregada](https://www.figma.com/design/bRo8jpToOllqF5iKzCZG5N/UFROSafe?node-id=53-1502) | Flujo 5:82 | Editable optional text; simulated input labeled. |
| A05P | [Foto opcional](https://www.figma.com/design/bRo8jpToOllqF5iKzCZG5N/UFROSafe?node-id=53-1525) | Flujo 5:82; HD error state | Recovery and truthful capability. |
| A06 | [Revisa antes de enviar](https://www.figma.com/design/bRo8jpToOllqF5iKzCZG5N/UFROSafe?node-id=53-1548) | Flujo 5:85 | Nielsen: editable summary before send. |
| A06T | [Revisa antes de enviar](https://www.figma.com/design/bRo8jpToOllqF5iKzCZG5N/UFROSafe?node-id=53-1579) | Flujo 5:85 | Recognition and edit before send. |
| A07 | [Enviando reporte…](https://www.figma.com/design/bRo8jpToOllqF5iKzCZG5N/UFROSafe?node-id=53-1610) | Flujo 5:85–5:88 | Nielsen: explicit progress and no silent success. |
| A08 | [Reporte recibido](https://www.figma.com/design/bRo8jpToOllqF5iKzCZG5N/UFROSafe?node-id=53-1626) | Flujo 5:88; CJM last phase | Peak-End: receipt, tracking code, next action. |
| C01 | [Consulta tu reporte](https://www.figma.com/design/bRo8jpToOllqF5iKzCZG5N/UFROSafe?node-id=53-1647) | Flujo 5:128 | Recognition: example format; contextual error. |
| C01F | [Consulta tu reporte](https://www.figma.com/design/bRo8jpToOllqF5iKzCZG5N/UFROSafe?node-id=53-1672) | Flujo 5:128 | Visible entered value and predictable submit. |
| C01E | [Revisa el código](https://www.figma.com/design/bRo8jpToOllqF5iKzCZG5N/UFROSafe?node-id=53-1696) | Flujo 5:128; HD error | Nielsen: specific field-level recovery. |
| C02 | [Mis reportes](https://www.figma.com/design/bRo8jpToOllqF5iKzCZG5N/UFROSafe?node-id=53-1711) | Flujo 5:131 | Visibility: simulation disclosed; no new Account flow. |
| C03 | [Estado del reporte](https://www.figma.com/design/bRo8jpToOllqF5iKzCZG5N/UFROSafe?node-id=53-1732) | Flujo 5:142; OPEN_QUESTIONS | Visibility: known receipt separated from unconfirmed resolution. |
| C04 | [No encontramos ese código](https://www.figma.com/design/bRo8jpToOllqF5iKzCZG5N/UFROSafe?node-id=53-1760) | Flujo code lookup; HD error | No blame; actionable recovery. |
| B01 | [Mapa de riesgos](https://www.figma.com/design/bRo8jpToOllqF5iKzCZG5N/UFROSafe?node-id=53-1776) | Flujo 5:104; public map privacy pending | Visibility: empty state with meaning and safe privacy. |
| B02 | [Detalle de ubicación](https://www.figma.com/design/bRo8jpToOllqF5iKzCZG5N/UFROSafe?node-id=53-1804) | Flujo 5:107 | Data minimization; location never presented as verified. |
| B03 | [Filtrar mapa](https://www.figma.com/design/bRo8jpToOllqF5iKzCZG5N/UFROSafe?node-id=53-1825) | Flujo 5:110 | Recognition and reset; no invented campus list. |
| B03S | [Filtrar mapa](https://www.figma.com/design/bRo8jpToOllqF5iKzCZG5N/UFROSafe?node-id=53-1844) | Flujo 5:110 | Selection shown by text and check, not color alone. |
| B04 | [Sin resultados con este filtro](https://www.figma.com/design/bRo8jpToOllqF5iKzCZG5N/UFROSafe?node-id=53-1863) | Flujo 5:110; HD empty state | Clear empty-state semantics. |
| X01 | [No pudimos enviar el reporte](https://www.figma.com/design/bRo8jpToOllqF5iKzCZG5N/UFROSafe?node-id=53-1887) | HD recovery for 5:85; offline pending | System status and actionable error, no offline claim. |
| X02 | [Seguimiento no disponible](https://www.figma.com/design/bRo8jpToOllqF5iKzCZG5N/UFROSafe?node-id=53-1904) | HD recovery for 5:142 | Nielsen: understandable error and retry. |
| X03 | [Mapa no disponible](https://www.figma.com/design/bRo8jpToOllqF5iKzCZG5N/UFROSafe?node-id=53-1920) | HD recovery for 5:104 | Truthful system status and recovery. |

## Three decisions required from a human

1. Accept / modify / reject the privacy choice and limits (A01/A02/A02I/review); cite the actual frame and explain why.
2. Accept / modify / reject UFRO blue + proposed campus accent + Montserrat + existing bandurria; assess campus relevance without implying institutional endorsement.
3. Accept / modify / reject flow coverage, optional evidence, code-based closure and empty-map semantics; walk through the prototype and link findings.

Do not fill the decisions, mark a rubric gate, classify the turn as non-artifact, or run review-log/checkpoint on behalf of the human.

## Remaining evidence / decisions

Human Low-Fi was not located. Persona 3 inconsistencies remain unresolved. Institutional privacy/metadata, authentication, categories, emergency channels, status vocabulary, offline behavior and public map data require evidence-backed human decisions. CJM is present in Figma at 8:3; it is no longer an unknown source location.

## Logging and learning

Prompt AI-20261021T025813Z-2eb665194d6e was captured before work; commit **3e715cc**, push confirmed on the then-current default branch. Do not duplicate it. Actual work is isolated on **ux/vicente-hito1-hd**.

Two defect lessons were proposed, not approved:
- ERR-20261021T031535Z-4d86ce1502 — wrapped text/header sizing.
- ERR-20261021T031806Z-4c82518c69 — intrinsic reference image sizing/FIT.

The initial first-lesson command saved its JSON but could not stage due to Git permissions; it is included in the implementation evidence commit rather than recreated. The second proposal was committed as **72dc719**. No active approved rule was edited.

See figma-hito1-state.json for IDs and figma-hito1-audit.json for machine-readable evidence. The JS/JSON construction fragments are historical implementation aids, **not idempotent replay scripts**; do not rerun them against this file without fresh inspection and ID reconciliation. Git evidence is not a Figma version backup.

## Repository validation

`python tools/harness.py audit --mode working` and `python tools/design_rules.py check` both passed. Four prompts remain unreviewed; release is not approved. Implementation evidence was committed as `c93be03` on the UX feature branch, separately from prompt capture and lesson proposal commits.
