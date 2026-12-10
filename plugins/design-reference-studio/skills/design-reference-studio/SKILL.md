---
name: design-reference-studio
description: Find visual references for posters or UI/UX, with source-linked images and optional application plans or image drafts.
metadata:
  version: "0.8.1"
---

# Design Reference Studio

Use available host tools; no bundled crawler or generator. Respond in the user's language.

For visual review of video, mute the player or browser tab before playback and recheck when switching videos. If mute cannot be confirmed, keep playback paused and use still frames or transcripts.

## Mode and task state

Modes: `poster` (포스터, including graphic/branding references) or `uiux` (UI·UX). Honor a clear request or prior selection; otherwise ask once with **포스터 / UI·UX** choices and wait. Use a supported choice tool, or chat. If both are requested, ask which to start with. Switch when requested; never silently choose a default.

Keep `mode`, `goal`, `must`, `flexible`, `avoid` in conversation context, not mandatory files. Preserve core subject/task and explicit constraints; inferred choices remain assumptions. Compatible tensions (“dark green yet refreshing”) are not conflicts. Ask one focused question and wait if must conditions cannot coexist.

Reuse these conditions through search, application and checking. Feedback updates only changed fields; retain chosen IDs and user selections. A new subject/task replaces stale conditions. Missing history stays unknown. This state does not alter the v2 export schema.

## Route

- **Discover:** read only [poster](references/search-playbook.md) or [UI/UX](references/uiux.md). Search → open actual source → inspect pixels → reject conflicts/duplicates. Cover the subject/task with an anchor; complementary references cover other conditions. URLs/text are not pixel inspection. Retain ID/source, inspection, covered condition/role and selection.
- **Refine:** reuse references; search only for a gap caused by changed requirements.
- **Apply / draft / edit:** read [compose-and-draft](references/compose-and-draft.md) for reference mapping, edit scope and checks. For poster drafts, select a layout reference and pass its actual image at generation when supported. Local edits reuse existing sources when they suffice.
- **Present:** read [presentation](references/presentation.md) once. Default: 3 images, each stable ID/title and actual source link. Keep selection reasoning internal unless asked.
- **Specialist output:** only for requested interaction checks or editable/prototype output, read [specialist-output](references/specialist-output.md).
- **Export:** only on request read [output-contract](references/output-contract.md) and run its checker. Ordinary chat needs no JSON.

## Economy defaults

- Load only the active route's documents, once per task; re-read after relevant changes or missing context. No speculative generator guide, schema or tests.
- First pass: up to 2 focused queries, up to 6 leads; inspect best candidates until 3 fit. Replace rejected candidates or cover gaps. Thumbnails alone are insufficient.
- For missing essentials, allow one targeted pass of up to 2 queries, then deliver fewer with a brief gap. User-requested breadth overrides these defaults.
- Use bounded search/DOM output for navigation and screenshots for visual judgment; avoid duplicate full-page dumps. Keep source/image checks despite the budget.
- Retain compact state, selected references, delivery status and latest material failure; drop verbose rejected-candidate logs. No repeated summaries or token counters.
- Default output is cards plus a short necessary limitation. Generate only when requested. State tool limits once; do not invent references. Budgets are instructions, not enforced counters.

Maintenance only: [integration provenance](references/integration-sources.md).
