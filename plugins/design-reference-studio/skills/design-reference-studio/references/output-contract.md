# Output contract v2

Read for exports/structured handoffs. Chat-only output follows [presentation.md](presentation.md), without creating files.

## Deliverables and version

Create `design-brief.md` and UTF-8 `references.json` in a new workspace output subfolder. v2 replaces the ambiguous v1 `verification` with separate inspection/presentation states. Preserve old exports; migrate only when requested. Do not mix versions or invent file paths.

```json
{
  "schema_version": 2,
  "brief_version": 1,
  "original_request": "독립서점 여름 포스터, 청량하지만 유치하지 않게",
  "conditions": [],
  "references": [],
  "selection": [],
  "feedback_history": [],
  "handoff": {"mode": "text_only", "image_files": [], "target_ai": null},
  "limitations": []
}
```

This illustrates structure, not researched references. Use the user's actual wording. Empty arrays are valid.

An optional `shortlist` array contains reference IDs recommended in the current result, distinct from user `selection`. It must contain existing, inspected references without duplicate IDs or projects under the default one-result-per-project rule. A requested internal candidate registry may contain repeated projects. This optional field preserves compatibility with existing v2 records.

For the first structured snapshot, start `brief_version` at 1 when no prior numeric version is available. After that, increment once per user revision, not once per changed property. A first export may summarize an existing conversation without inventing historical numbered versions.

## Conditions

Each condition: `field`, `value`, `origin` (`explicit`/`inferred`), `required` boolean, and `evidence` (user wording or interpretation rationale). Put negatives in exclusion fields. Explicit preferences are not automatically mandatory; preserve core emphasis such as Hangul-dominant typography when filtering.

## Reference fields

| Field | Value |
| --- | --- |
| `id`, `project_key` | Stable artwork ID and project grouping key |
| `title`, `title_origin` | Confirmed title with `source`, or neutral description with `descriptive` |
| `discovered_title`, `discovered_url` | Lead text/URL, nullable |
| `source_url` | Actual opened pin/project URL, or null |
| `source_kind` | `original`, `secondary`, `unknown`, independent from image inspection |
| `original_url` | Actual opened original project URL, otherwise null |
| `image_locator` | Exact image URL or unambiguous image caption/position, otherwise null |
| `inspection` | `page_opened` boolean, `image_seen` boolean, `evidence` string or null |
| `presentation` | Delivery state below |
| `fit` | `direct`, `adjacent`, `conflict`, `unknown` |
| `roles` | Elements from `palette`, `typography`, `layout`, `texture`, `mood` |
| `observations` | Internal visible properties with `element`/`description`; empty for unseen images |
| `mismatches` | Internal known differences |
| `rights` | `status`: `unknown`/`restricted`/`permitted`; `evidence_url`: actual terms URL or null |

Creator is optional internal metadata, never a required card field. `permitted` concerns the proposed attachment/redistribution use, not public visibility.

`roles` may be empty for an unassessed candidate. Selected roles must be a nonempty list of supported elements. Condition field/value/evidence entries are nonempty strings. Inspection evidence describes what was actually seen; do not manufacture it for validation.

## Delivery state

`presentation` contains:
- `method`: `native_preview`, `browser_screenshot`, `remote_embed`, or `link_only`.
- `tool_preview_returned`: true only when actual image data was emitted through that output path; false for known non-output; null if historical evidence is unavailable.
- `final_image_emitted`: true only when a real supported final-response image was included; false for known non-output; null if historical evidence is unavailable.
- `user_display`: `unknown`, `confirmed`, or `failed`.
- `display_evidence`: user confirmation or observed relevant output evidence, otherwise null.
- `failure_reason`: known delivery failure, otherwise null.

Tool preview does not imply final-image output; neither implies confirmed user display. Unknown is not failure. For link-only output both image booleans are false. A failed earlier method may be recorded in `failure_reason` even if a fallback is used; do not claim the fallback was confirmed merely because it returned bytes.

`link_only` cannot claim `user_display: confirmed` for an image in this delivery. Seeing artwork on a source page is inspection, not proof that the link-only answer displayed it.

## Consistency

- `image_seen: true` needs an image locator and actual pixel inspection, not a text marker.
- An inspected Pinterest pin may be `secondary` while `original_url` is null.
- `source_url` is the actual opened page, not a guessed URL/CDN-only image. Seeing an image in search does not establish that the pin/project was opened.
- Recommend/select only opened-source, image-seen references without a core conflict. Keep conflict/unseen records only when an explicit research log is wanted.
- Missing provenance does not block reference selection; attachment permission is separate.
- Known image-output booleans and display evidence must describe actual outputs, not planned actions.

## Feedback and selection

Feedback: `reference_id`, `element`, `sentiment` (`positive`/`negative`), `evidence_origin: user_report`, user `evidence`, reversible `before`/`after` conditions, and resulting `brief_version`.

Record only known changes. Do not invent an earlier empty selection, prior numeric versions, or an earlier incorrect layout preference to construct a history. If a prior value is unavailable, use null and state the missing history briefly in internal limitations. Preserve a known existing selection in both before/after states when the user says to keep it.

Unknown IDs need clarification. User preference about an unseen image does not establish its palette. Preserve selected IDs across revisions unless the user changes them.

Selection: `reference_id`, `roles`, `selected_by` (`user`/`assistant_proposal`). Do not claim the user chose an assistant-proposed set.

## Handoff

Default mode is `text_only` with no `image_files`. Use `images_attached` only for actual permitted attachments/bundled files supported by the destination. Each file entry identifies the reference and actual path relative to the brief. Do not bundle images with unknown redistribution permission.

Each `image_files` entry has `reference_id` and `path`. The ID belongs to `selection`; the path is relative to the export folder, stays inside it after resolving symlinks, and identifies an existing PNG/JPEG/GIF/WebP with a matching basic header. SVG and other formats are not supported by this checker. A filename does not establish image validity or permission.

Markdown includes requirements, selected IDs/roles/source links, exclusions, and a copyable prompt. Detail belongs in this requested export, not ordinary search cards. For text-only exports state: “이미지는 첨부되지 않았습니다. 아래는 시각적 특징을 설명한 텍스트 브리프입니다.” URLs do not prove the destination AI saw images.

Without user selection, label an immediate proposed set as an assistant proposal. Without eligible references, export requirements only and state that no reference-based selection was possible. Do not request whole-work copying when only one element was selected, or promise accurate generated Hangul without checking actual output.

## Read-only consistency check

From the skill directory run:

```sh
python3 scripts/check_references.py /absolute/path/references.json
```

Requires Python 3.9+; no third-party packages or network. Reports JSON with `ok` and `errors`. Exit 0: consistent record; exit 1: contract violation; exit 2: CLI/read/JSON error. `--help` prints ordinary usage. Integers over 128 digits and excessively nested input are rejected as parse-limit errors.

The checker reads the record and attachment headers without modifying files. It checks IDs, roles, versions, URL syntax, selection/shortlist eligibility, contradictory delivery states, and recorded attachment permission/path consistency. Credential-bearing, loopback, private-IP, and local-host source URLs are rejected syntactically. No DNS resolution or remote reachability checks occur.

Passing does not prove research truth, source authenticity, full image decodability, permission validity, taste fit, or client rendering. Markdown prose and history semantics are not validated. Ground those judgments in actual evidence. Correct underlying errors rather than changing truth values to satisfy the checker. Ordinary chat searches need no saved record.
