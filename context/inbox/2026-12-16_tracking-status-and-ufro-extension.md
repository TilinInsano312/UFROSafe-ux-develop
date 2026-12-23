# Inbox note — tracking status vocabulary and UFRO Prevención extension

**Status:** pending human review (not an approved decision).
**Supplied by:** team member TomasJaures, in the chat prompt captured as `AI-20261216T215339Z-3c26d0636db7` (2026-12-16).
**Affects:** `OPEN_QUESTIONS.md` items "follow-up workflow and status vocabulary" and "official UFRO emergency contact/escalation procedure".

## 1. Report status vocabulary (supplied by the team member)

| Status (UI, Spanish) | Meaning shown to the user (UI, Spanish) |
| --- | --- |
| Enviando | Registrando tu reporte y ubicación... |
| Recibido | Reporte ingresado correctamente. |
| En revisión por Prevención | El equipo de Prevención está evaluando tu caso. |
| Acción asignada | Se generó una orden de reparación. |
| Resuelto | Peligro controlado y caso cerrado. |

**Extra state proposed by the AI (needs team acceptance):** `Revisado sin reparación` with the text "Prevención revisó tu caso y no requiere reparación." The goal is to avoid implying that every report ends in a repair order, for example after a duplicate report or when no risk was confirmed.

The source context (§6.7) lists a provisional flow, Received → Under review → Preventive action → Closed. The supplied vocabulary is consistent with it. It still has to be validated against the real UFRO Prevención process before it is moved to `context/decisions/`.

## 2. UFRO Prevención de Riesgos extension

- Extension (anexo) **6999**, assigned to "Prevención de Riesgos" UFRO, as supplied by the team member.
- Open points to verify:
  - An internal extension usually cannot be dialled from a mobile phone without the switchboard number. Confirm the full dialable number.
  - Confirm the opening hours, and whether the extension is suitable for emergencies or only for risk reports.

## Where it is used in Figma (HD v3)

- Status screens: `05_Secondary_Tracking` and `08_Clickable_Prototype`.
  - `C03 · Estado del reporte` (Recibido).
  - `C03.0` to `C03.5`.
  - `C02 · Mis reportes`, which has one example report per status.
- Components in `03_Foundations_Components / Componentes v3 · Seguimiento`:
  - `UFROSafe v2/StatusHeader`
  - `UFROSafe v2/StatusStep`
  - `Icon/wrench`
- Emergency screen: `E00 · Busca ayuda ahora` on pages 04 and 08, row "Prevención UFRO · 6999".

## Requested human action

1. Confirm or correct the status vocabulary, including the proposed extra state, with an owner and evidence.
2. Verify the 6999 extension and the full number.
3. If approved, add a record in `context/decisions/` and update `OPEN_QUESTIONS.md` through a reviewed commit.
