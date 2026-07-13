# Field guide — what goes in each intake field, and the JSON schema

Fill answers in **plain business language**. Where the source documents don't say, write **TBC**. Reuse persona names, glossary terms, module codes and the Feature ID from the Product Context Pack.

## Pointers (what the skill should read)
- **P1** — Where the Product Context Pack is (e.g. `TalonRev/PRODUCT-CONTEXT/`; read INDEX.md first).
- **P2** — Module + process this feature sits in, and the Feature ID (e.g. "Module: Major Unit Deal (TR-MUD); Process: MU-D step 1; epic PHNX-14324").
- **P3** — The feature-specific materials read (name each source doc and what it gave); note wireframe links.
- **P4** — How they were supplied (feature folder `existing-docs/`, chat, etc.).

## A. Basics → §1 Header & §3 Overview
- **A1** feature/epic name · **A2** short code / Feature ID · **A3** owner & approver · **A4** parent initiative & phase · **A5** one-sentence description of the capability.

## B. Why it matters → §3 Overview & Objectives
- **B1** problem & who feels it · **B2** value & to whom · **B3** the 3–5 objectives ("done" looks like).

## C. Who uses it → §2 Personas & Roles
- **C1** each persona (reuse Context-Pack names), role, what they do · **C2** access levels / who can do what (permissions, PII visibility).

## D. The main journey → §4 Process Flow
- **D1** one-sentence objective of the end-to-end flow · **D2** the flow as a short paragraph naming personas & key screens · **D3** the flow as numbered steps (name the persona on each).

## E. Before & after → §5 Upstream & Downstream
- **E1** where users arrive from (and who) · **E2** what it leads into downstream (and who) · **E3** what shared context it passes on so nothing is re-entered.

## F. Features → §6 (repeatable: one block per feature)
Each feature item: `name`, `description` (plain English, what the user does), `priority` (Must/Should/Could), `screens` (where it lives), `acceptance` (business acceptance criteria, one numbered point per line).

## G. How each feature works (transactions) → §8A (repeatable: one block per transaction)
Each transaction item: `name` (+ which feature), `trigger` (what starts it), `information` (what it uses), `happens` (what the system does, plain English), `sees` (what the user sees). Leave the query/API for the PRD's §8A — not here.

## H. Connections → §7 Dependent Features
- **H1** which other features/systems it connects to · **H2** for each: what the connection is for, what information passes, what action sets it off.

## I. Screens → §8 Screens / UI
- **I1** list the screens, each with its purpose and key contents (derive from wireframes/screenshots; describe panels, fields, grids, buttons in plain language).

## J. The rules (NFRs) → §9
- **J1** security / who-can-see-what · **J2** performance expectations · **J3** data volume & growth (use Context-Pack baselines; TBC if unknown) · **J4** peak load.

## K. The data → §10 Data & Field Reference
- **K1** the main records (business objects) and their key fields; include screen fields, data types, limits and validation from spreadsheets/wireframes.

## L. Dependencies, constraints, open questions, scope → §11–§13
- **L1** what must exist for this to work · **L2** hard constraints · **L3** open questions (include the source docs' own queries and any wireframe-vs-FRD conflicts) · **L4** explicitly out of scope / future.

---

## JSON schema for `build_intake_form.py`

```json
{
  "pointers": {"P1": "", "P2": "", "P3": "", "P4": ""},
  "A": {"A1": "", "A2": "", "A3": "", "A4": "", "A5": ""},
  "B": {"B1": "", "B2": "", "B3": ""},
  "C": {"C1": "", "C2": ""},
  "D": {"D1": "", "D2": "", "D3": ""},
  "E": {"E1": "", "E2": "", "E3": ""},
  "features": [
    {"name": "", "description": "", "priority": "Must", "screens": "", "acceptance": "1. ...\n2. ..."}
  ],
  "transactions": [
    {"name": "", "trigger": "", "information": "", "happens": "", "sees": ""}
  ],
  "H": {"H1": "", "H2": ""},
  "I": {"I1": ""},
  "J": {"J1": "", "J2": "", "J3": "", "J4": ""},
  "K": {"K1": ""},
  "L": {"L1": "", "L2": "", "L3": "", "L4": ""}
}
```

`features` and `transactions` are arrays — add as many items as the feature has. All keys are optional; anything omitted is left blank in the form (use "TBC" rather than blank when the source is silent but the field is expected).
