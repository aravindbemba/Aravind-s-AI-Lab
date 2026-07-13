---
name: create-prd-intake-form
description: >-
  Populate the team's PRD Intake Form for a feature from the documents already
  in that feature's existing-docs/ folder plus the shared Product Context Pack.
  Use this skill whenever the user wants to draft, pre-fill, generate or
  "auto-populate" an intake form for a feature, says "create the intake form
  from these docs", "fill the intake from the FRD / wireframe / notes", "build
  the PRD intake for feature X", or has dropped an old FRD, process doc,
  wireframe or notes into a feature folder and wants them turned into the
  structured intake. It reads the feature's existing-docs/ (and intake/ if
  present) and the PRODUCT-CONTEXT pack, derives answers in plain business
  language, marks unknowns as TBC and conflicts as Open Questions, and writes a
  populated intake .docx — with the Example column removed — into the feature's
  intake/ folder. The output is the input to the create-prd skill.
---

# Create a PRD Intake Form from a feature's documents

This skill does the first leg of the PRD workflow: it turns whatever already exists for a feature — an old/partial FRD, a process document, wireframes, spreadsheets, notes — into a **populated PRD Intake Form** in the team's standard structure, with **no Example column** (those examples are guidance for hand-filling and only clutter a generated form). The finished intake then feeds the **create-prd** skill.

It is the inverse of guessing: instead of inventing content, it extracts what the source documents and the shared product context actually say, and flags everything they don't.

## Inputs — three layers (read in this order)

1. **Product Context Pack** (`PRODUCT-CONTEXT/`, shared) — read its `INDEX.md` first, then open only the relevant entries. Reuse its **persona names, glossary terms, module codes, process names, ID conventions and NFR/data-volume baselines** so the intake is consistent with every other PRD. Map this feature to its module (`module-map.md`), its process (`process-flow-dictionary.md`) and its registry row in `feature-list.xlsx` (Feature ID, Phase).
2. **Feature supporting materials** — everything in the feature's `existing-docs/` folder (and anything attached in chat). **Enumerate every file and read each by type — never silently skip one:**
   - **Old FRD / PRD / BRD / notes (Word/PDF/text)** → objective, scope, functional requirements, business rules, NFRs, dependencies, open questions.
   - **Wireframes / screenshots (images)** → the screen list and on-screen fields (§I, §K), and behaviour/acceptance points (§F).
   - **Spreadsheets (.xlsx/.csv)** → data fields, types, validation → the data dictionary (§K).
3. **An existing intake** in `intake/`, if one is already there — treat it as a starting draft to extend, not overwrite blindly.

**Precedence:** feature-specific materials win for this feature's specifics; the Context Pack governs shared definitions and consistency; **genuine conflicts become Open Questions (L3)** — record them, don't resolve silently. See `references/field-guide.md`.

## Where to read and write (feature folder)

Each feature has a folder `<FeatureID> — <name>/` with `intake/`, `existing-docs/`, `PRD/`, `user-stories/`. Read `existing-docs/` (+ `intake/`) and the Context Pack; **write the populated form into `<feature>/intake/`** as `<FeatureID>_PRD-Intake-Form_v1.docx` (increment the version if one already exists). If the feature folder or Feature ID isn't clear, ask the user (look the ID up in `feature-list.xlsx`).

## Workflow

1. **Locate the feature.** Confirm the feature folder and Feature ID. List the files in `existing-docs/` and `intake/`.
2. **Read the context.** `PRODUCT-CONTEXT/INDEX.md`, then the relevant pack files. Note the module, process, persona names and Feature-ID/Phase for this feature.
3. **Read every source document** in `existing-docs/` (and attachments), by type. For PDFs/images, extract the text/fields; for spreadsheets, read the columns.
4. **Derive the answers** for Pointers + sections A–L, in **plain business language**, following `references/field-guide.md`:
   - Reuse Context-Pack persona names, glossary terms and module/Feature IDs verbatim.
   - List each distinct capability as its own **feature** block (F) and each step as a **transaction** block (G) — there can be several of each.
   - Where the sources genuinely don't say, write **TBC** (becomes an Open Question in the PRD). Put real conflicts and the source docs' own open questions into **L3 Open Questions**.
   - Cite where a fact came from when useful (e.g. "from the wireframe", "per the FRD §12").
5. **Write the answers JSON** (schema in `references/field-guide.md` and the script header) to a temp file.
6. **Build the form** with the bundled script:
   ```bash
   python3 scripts/build_intake_form.py <answers.json> "<feature>/intake/<FeatureID>_PRD-Intake-Form_v1.docx"
   ```
   The script fills the bundled no-Example template, cloning the F and G blocks to match the number of features/transactions. (If a template that still has an Example column is ever passed, the script strips it — the output never shows examples.)
7. **Report coverage and gaps.** Tell the user which sections are solid, what was marked TBC, and the Open Questions raised. Invite them to review and edit, then hand off to **create-prd**.

## Rules that matter

- **No Example column in the output.** This is the whole point — the generated form is for answering, not for showing worked examples.
- **Plain business language.** Keep technical detail (queries, APIs, field names) out of the narrative answers; those belong in the PRD's §8A later, not the intake.
- **Don't invent.** Thin sources → TBC and Open Questions, not confident filler. A faithful, partial intake is more useful than a padded one.
- **One feature block per capability, one transaction block per step.** Don't cram several features into one block.
- **Reuse, don't rename.** Persona names, glossary terms, module codes and the Feature ID come from the Context Pack.

## Hand-off

The populated intake form is the input to **create-prd**. After the user reviews it, run create-prd against the same feature folder + the Context Pack.

## Worked reference

`references/field-guide.md` lists every field (Pointers, A–L), what to put in it, and the exact JSON schema the build script expects.
