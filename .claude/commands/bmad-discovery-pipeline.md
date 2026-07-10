---
description: Run the BMAD-style discovery pipeline end-to-end — Analyst → PM → UX Expert → PO → SM — chaining each agent's output into the next stage's input.
argument-hint: [rough idea, or path to an existing project-brief.md/prd.md to resume from]
---

# BMAD Discovery Pipeline

Run the full discovery-to-ready-for-dev pipeline for: **$ARGUMENTS**

This command chains five agents in sequence. Each stage reads the file(s)
the previous stage produced — don't skip a stage just because the next
agent could theoretically guess at missing input. If a stage's required
input file doesn't exist yet, run the earlier stage(s) first, or ask the
user for it.

> **Agent status note:** `analyst-agent` and `pm-agent` are installed in
> `.claude/agents/`. `ux-expert-agent`, `po-agent`, and `sm-agent` are
> **planned but not yet installed** — Stages 3-5 will fail to resolve until
> those agent files exist at those exact names. If a stage's agent isn't
> installed when this command runs, stop at that stage, tell the user
> which agent is missing, and report how far the pipeline got.

## Stage 1 — Discovery brief

Invoke the `analyst-agent` subagent with the idea/context above (or the
resume path, if one was given). It runs structured discovery Q&A and
writes `briefs/<slug>-project-brief.md`.

Wait for it to finish and confirm the brief path before continuing.

## Stage 2 — PRD

Invoke the `pm-agent` subagent in **PRD mode**, pointing it at the brief
from Stage 1 (`brief_path`). It runs its gap-filling interview (MoSCoW
prioritization, NFRs, stakeholders) and writes `prds/<slug>-prd.md`.

Wait for it to finish and confirm the PRD path before continuing.

## Stage 3 — UX/UI specification

Invoke the `ux-expert-agent` subagent, pointing it at the PRD from Stage
2. Expected responsibilities (once installed): translate the PRD's
functional requirements and Epics into a UI/UX specification — key
screens/flows, information architecture, and interaction/accessibility
notes — written to `ux/<slug>-ux-spec.md`.

## Stage 4 — PO validation & sharding

Invoke the `po-agent` subagent, pointing it at the brief, PRD, and UX
spec produced so far. Expected responsibilities (once installed): run a
master checklist validating consistency across brief/PRD/UX spec (no
contradictions, no orphaned requirements), then shard the PRD's Epics into
per-epic files ready for story drafting, written to `epics/<slug>-epic-<N>.md`.

## Stage 5 — Story drafting

Invoke the `sm-agent` subagent, pointing it at the sharded epics from
Stage 4 and the architecture doc (ask the user for the architecture path
if one hasn't been produced elsewhere in this project). Expected
responsibilities (once installed): draft the next dev-ready story with
full Acceptance Criteria, written to `stories/<slug>-epic-<N>-stories.md`
— reuses the same output convention `pm-agent`'s stories mode already
uses, so don't duplicate a story file `pm-agent` already wrote for that
epic.

## Final output

After the pipeline stops (either because it completed Stage 5, or because
an uninstalled agent blocked further progress), report:

```
## BMAD Discovery Pipeline — <idea/slug>

- [x|blocked] Stage 1 — Brief: briefs/<slug>-project-brief.md
- [x|blocked] Stage 2 — PRD: prds/<slug>-prd.md
- [x|blocked] Stage 3 — UX Spec: ux/<slug>-ux-spec.md
- [x|blocked] Stage 4 — Epics: epics/<slug>-epic-*.md
- [x|blocked] Stage 5 — Stories: stories/<slug>-epic-*-stories.md

<If blocked: name the missing agent and what installing it needs to cover
before this stage can run.>
```
