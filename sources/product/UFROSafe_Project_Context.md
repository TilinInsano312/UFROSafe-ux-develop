# UFROSafe — Project Context

## 1. Project Overview

**UFROSafe** is a mobile application focused on **accident prevention within Universidad de La Frontera (UFRO)** through the rapid reporting of **near misses and potentially unsafe situations**.

A near miss is a situation in which an injury, accident, or material damage could have occurred, but ultimately did not. Examples include a slippery floor that almost causes a fall, an object that nearly hits someone, defective infrastructure, or unsafe equipment that has not yet caused harm.

The project assumes that the main challenge is not only technical. A reporting system can work correctly and still fail if people do not use it. Users may avoid reporting because the process takes too long, because they do not know whether the situation is worth reporting, or because they fear being identified, blamed, or sanctioned.

For this reason, UFROSafe is designed around three core principles:

- **Speed**
- **Privacy**
- **Trust**

The system should make reporting easier than ignoring the risk.

---

## 2. System Domain

UFROSafe belongs to the domain of:

> **Safety and risk prevention in university environments.**

More specifically, it operates within the subdomain of:

> **Reporting and preventive management of near misses, unsafe conditions, and risk situations inside university facilities.**

The system is related to areas such as:

- Occupational and university safety.
- Risk prevention.
- Incident and near-miss reporting.
- Preventive culture.
- Risk communication.
- User experience.
- Privacy and anonymity.
- Spatial identification of unsafe areas.
- Report tracking.

The primary focus is **prevention before an accident occurs**, rather than emergency response after harm has already happened.

---

## 3. Problem Statement

Within a university, many unsafe situations do not immediately result in injury or damage. Because nothing serious happened, these situations may never be reported.

For example:

> A student almost slips on a wet floor but manages to regain balance and is not injured.

Even though no accident occurred, the unsafe condition remains and may later cause an actual injury.

UFROSafe addresses three main barriers that reduce the likelihood of reporting.

### 3.1 Reporting Friction

If reporting requires:

- Creating an account.
- Logging in.
- Filling out long forms.
- Writing extensive descriptions.
- Navigating several screens.

the user may decide that reporting takes too much time.

### 3.2 Fear of Identification or Punishment

Students, staff members, or faculty may avoid reporting if they believe that:

- Their identity will be exposed.
- They may be blamed for the incident.
- The report may result in sanctions.
- The report may create conflict with another person.
- Supervisors or other members of the institution may know who reported it.

### 3.3 Lack of Feedback

If a person sends a report and never receives confirmation or information about what happened afterwards, they may develop the perception that:

> “Reporting does not make a difference.”

This can reduce future participation.

---

## 4. General Objective

The main objective of UFROSafe is:

> **To facilitate the fast and trustworthy reporting of near misses and risk situations within Universidad de La Frontera, generating preventive information that can help identify unsafe conditions before they become actual accidents.**

The application should minimize the effort required between:

**Detecting a risk → deciding to report → recording the essential information → submitting the report.**

---

## 5. Target Users

The project currently considers three main user groups within the university community.

### 5.1 Students

Students may detect risks while:

- Moving between buildings.
- Using classrooms.
- Using laboratories or workshops.
- Participating in academic activities.
- Using sports facilities.
- Using common university spaces.

Reporting is not their main activity, so the interaction must be especially fast and simple.

### 5.2 Staff Members

Staff members may encounter risks during administrative, operational, maintenance, technical, or service-related activities.

In some contexts, they may have a stronger concern regarding identification, responsibility, or possible consequences after reporting a problem.

### 5.3 Faculty Members

Faculty members may detect unsafe conditions in:

- Classrooms.
- Laboratories.
- Workshops.
- Research spaces.
- Practical teaching activities.

They may use UFROSafe both as members of the university community and as people responsible for environments in which students participate.

---

## 6. What UFROSafe Does

The core function of UFROSafe is to allow a person to **report a near miss quickly and with a clear level of privacy**.

The conceptual main flow is:

**Detect risk → Report → Choose privacy → Provide minimum information → Submit → Receive confirmation → Follow the report.**

### 6.1 Near-Miss Reporting

The user can register a situation that could have caused an accident.

The report should request only essential information, such as:

- Location.
- Risk category.
- Short description.
- Optional photographic evidence.

### 6.2 Configurable Privacy

Before providing incident details, the user should understand how their identity will be handled.

Two conceptual modes are considered:

#### Anonymous Report

The user's identity is not attached to the report.

#### Identified Report

The user voluntarily allows their identity to be associated with the report.

The difference between both modes must be explained clearly before sensitive data is requested.

### 6.3 Optional Evidence

The user may attach a photograph to provide visual context.

Photographic evidence should be optional so that the report can still be completed quickly.

### 6.4 Location

The user can indicate where the situation occurred.

This information may later support:

- Locating the risk.
- Identifying recurrent areas.
- Detecting concentrations of reports.
- Visualizing risk patterns inside the campus.

### 6.5 Risk Categories

UFROSafe may use predefined categories to reduce the amount of typing required.

Possible examples include:

- Infrastructure.
- Falls.
- Electrical risks.
- Obstacles.
- Laboratory risks.
- Equipment.
- Traffic or mobility.
- Other.

The final category taxonomy must be validated with the relevant university risk-prevention stakeholders.

### 6.6 Submission Confirmation

After a report is submitted, the system should immediately confirm that it has been received.

This reduces uncertainty and reinforces trust in the reporting process.

### 6.7 Report Tracking

The user should be able to check the status of a submitted report.

A conceptual status flow may include:

**Received → Under review → Preventive action → Closed**

These labels are provisional and must be validated against the actual institutional process.

### 6.8 Anonymous Tracking Code

An anonymous tracking code may allow users to consult the status of a report without exposing their identity.

This mechanism supports both:

- Privacy.
- Feedback after reporting.

### 6.9 Risk Map

The application may include a map showing reported risk locations or aggregated risk points inside the university.

The goal is not to expose reporters, but to support preventive awareness and identify recurring unsafe areas.

### 6.10 Privacy and Non-Punitive Communication

UFROSafe should clearly explain:

- What data is collected.
- Why it is collected.
- Who may access it.
- What anonymous reporting means.
- What identified reporting means.

The interface should communicate that the purpose of the system is **prevention rather than punishment**.

---

## 7. Primary System Function

Although UFROSafe may contain several features, one action has priority over all others:

> **Report a near miss quickly.**

The information architecture should therefore prevent secondary features from obstructing the main task.

From the home screen, the user should be able to immediately identify an action such as:

> **Report a Near Miss**

without navigating through multiple menus.

---

## 8. Near Miss, Accident, and Emergency

The system must distinguish between three different situations.

### 8.1 Near Miss

A dangerous situation occurred, but **no injury or damage resulted**.

This is the main object of UFROSafe.

### 8.2 Accident

The event resulted in injury, harm, or damage.

This may require institutional procedures beyond the main purpose of UFROSafe.

### 8.3 Emergency

There is an immediate danger or someone requires urgent assistance.

UFROSafe must **not replace official emergency channels**.

If the user identifies an emergency, the application should guide them toward the appropriate institutional emergency procedure.

---

## 9. System Scope

The conceptual scope of UFROSafe includes:

- Reporting near misses.
- Reporting unsafe conditions or risk situations.
- Configurable anonymity.
- Location capture.
- Optional photographic evidence.
- Risk categorization.
- Submission confirmation.
- Report tracking.
- Anonymous tracking through a code.
- Preventive visualization of risk locations.
- Mobile-first interaction.
- Clear privacy communication.
- Non-punitive language and messaging.

The solution is primarily designed for use within the **Universidad de La Frontera** context.

For the UXD/HCI project, the functional scope should remain deliberately limited and hierarchical rather than attempting to implement every possible feature.

---

## 10. System Limitations

### 10.1 UFROSafe Does Not Replace Emergency Services

UFROSafe is not intended to replace:

- Ambulance services.
- Firefighters.
- University security.
- Medical services.
- Official institutional emergency procedures.

### 10.2 UFROSafe Does Not Determine Responsibility

The application is not designed to determine:

- Who caused an incident.
- Who is responsible.
- Whether a person should be sanctioned.
- Legal responsibility.

Its purpose is preventive information collection.

### 10.3 UFROSafe Does Not Provide Medical Diagnosis

The system does not determine:

- Medical severity.
- Required treatment.
- Occupational responsibility.
- Legal consequences.

### 10.4 Anonymous Reporting Requires Institutional and Technical Validation

The interface may offer anonymous reporting, but the system should not promise absolute anonymity unless the technical architecture and institutional policies actually guarantee it.

The following aspects must be defined before implementation:

- Data stored by the application.
- Server-side metadata.
- Access permissions.
- Data retention policies.
- Institutional privacy rules.
- Legal obligations.

### 10.5 Report Quality Depends on User Input

Reports may contain:

- Incomplete information.
- Incorrect locations.
- Unclear photographs.
- Incorrect categorization.
- Ambiguous descriptions.

Good UX can reduce these problems, but cannot completely eliminate them.

### 10.6 Submission Does Not Guarantee Immediate Resolution

A successful submission means that the report was received.

It does **not** necessarily mean that the reported risk will be resolved immediately.

Resolution time depends on the institutional process behind the application.

### 10.7 Technical Dependency

The application depends on mobile devices and the infrastructure required to send information.

The following technical decisions are still pending validation:

- Offline behavior.
- Poor-connectivity behavior.
- Local draft saving.
- Synchronization strategy.

---

## 11. UX Constraints

### 11.1 The Report Must Be Short

The user will normally be doing something else when the risk is detected.

UFROSafe should therefore minimize:

- Number of screens.
- Mandatory fields.
- Text entry.
- Unnecessary decisions.
- Authentication requirements before reporting.

### 11.2 Avoid Long Text

Critical information should be communicated through:

- Short sentences.
- Categories.
- Clear icons.
- Strong visual hierarchy.
- Progressive disclosure.

### 11.3 Privacy Must Be Explained Before Reporting

Privacy cannot be hidden only inside terms and conditions.

Before reporting, the user should understand:

> **What will happen to their identity.**

### 11.4 The Primary Action Must Be Immediately Visible

The reporting action should not be hidden inside secondary menus.

### 11.5 Mobile Accessibility

The interface should consider:

- Adequate touch target sizes.
- Strong contrast.
- Readable typography.
- One-handed use when possible.
- Low cognitive load.
- Fast access to the critical action.

---

## 12. Out of Scope

To maintain a clear product scope, UFROSafe should not initially become:

- A university social network.
- A general UFRO communication platform.
- A disciplinary complaint system.
- A medical application.
- A system for assigning blame.
- A replacement for emergency protocols.
- A complete administrative occupational-safety management system.

These functions may require separate systems, procedures, and governance.

---

## 13. Value Proposition

UFROSafe can be summarized as:

> **UFROSafe enables students, staff members, and faculty to quickly report situations that could have caused an accident, while providing understandable privacy controls and a preventive, non-punitive experience.**

Its main differentiation should not depend on offering a large number of functions.

The core value is:

> **Fast reporting + understandable privacy + non-punitive communication + visible follow-up**

---

## 14. Central Design Principle

The central design principle of the project is:

> **If reporting a risk feels slower, harder, or more dangerous to the person than ignoring it, the system fails even if it works correctly from a technical perspective.**

UFROSafe must therefore reduce two forms of friction.

### Operational Friction

Reduce:

- Time.
- Steps.
- Typing.
- Navigation depth.
- Mandatory input.

### Psychological Friction

Reduce uncertainty about:

- Identity.
- Privacy.
- Responsibility.
- Possible consequences.
- Whether reporting is useful.

---

## 15. Main Product Flow

The primary conceptual flow is:

```text
Risk detected
    ↓
Open UFROSafe
    ↓
Report near miss
    ↓
Emergency check
    ↓
Choose privacy
    ├── Anonymous
    └── Identified
    ↓
Set location
    ↓
Select risk category
    ↓
Add optional evidence
    ↓
Review
    ↓
Submit report
    ↓
Confirmation
    ↓
Tracking code / report status
```

Secondary flows may include:

- Risk map.
- Report tracking.
- Account and privacy preferences.
- Information about privacy and non-punitive reporting.

---

## 16. Design Priorities

The current UX priorities are:

1. Reduce the time to begin a report.
2. Allow reporting without mandatory login when possible.
3. Make anonymity understandable before data capture.
4. Keep the number of mandatory fields low.
5. Allow evidence to remain optional.
6. Provide immediate submission confirmation.
7. Allow follow-up without requiring identity disclosure.
8. Maintain a clear distinction between near misses and emergencies.
9. Use preventive rather than punitive language.
10. Keep secondary functions away from the critical reporting path.

---

## 17. Pending Validation

The following aspects should be considered **open design or institutional decisions**, not final requirements:

- Who receives and manages UFROSafe reports.
- Official workflow after a report is received.
- Final status names.
- Official risk categories.
- Data retention rules.
- Exact anonymity guarantees.
- Institutional emergency escalation procedure.
- Offline and poor-connectivity behavior.
- Whether identified reports require institutional authentication.
- What information can be displayed publicly on the risk map.
- Which preventive actions should be communicated back to the reporter.

These decisions should be validated before being presented as definitive system behavior.

---

## 18. Short Project Description

> **UFROSafe is a mobile risk-prevention application for the Universidad de La Frontera community. It is designed to make near-miss and unsafe-condition reporting fast, understandable, and trustworthy. The system prioritizes low-effort reporting, configurable anonymity, optional evidence, location capture, report confirmation, and follow-up. Its design follows a preventive and non-punitive approach, recognizing that fear of identification and excessive reporting effort are major barriers to participation. UFROSafe does not replace emergency services or determine responsibility; it acts as a preventive reporting channel intended to help identify risks before they result in actual accidents.**

---

## 19. Academic Project Context

UFROSafe is being developed as part of the **User Experience Design and Human-Computer Interaction (UXD/HCI)** project at Universidad de La Frontera.

The course project focuses on designing an interactive solution through a user-centered design process, documenting the problem, solution scope, UX research artifacts, navigation flow, Customer Journey Map, Low-Fi evolution, and High-Definition interfaces.

The project documentation should distinguish clearly between validated findings, design decisions, and aspects that remain pending institutional or technical validation.

---

## 20. Recommended Use of This Document

This document can be used as a shared reference for:

- Project README documentation.
- Benchmark justification.
- Value Proposition Canvas interpretation.
- UX Persona alignment.
- Customer Journey Map.
- Navigation flows.
- Low-Fi and High-Definition prototype decisions.
- Scope definition.
- Functional and non-functional requirement discussions.
- Future Human-AI feature justification.
- Design rationale and evaluation.
