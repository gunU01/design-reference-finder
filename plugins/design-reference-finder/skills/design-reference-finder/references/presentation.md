# Image delivery and compact cards

Read before showing a shortlist. Prose does not replace visible artwork.

## Delivery decision

1. Prefer a native image/gallery preview supported by the current tool documentation. Pair each image with title/ID and source.
2. Use remote embeds only when supported and not already failed in the active task. Consult the current conversation for a reported failure; do not assume an earlier test or another conversation establishes this task's state. After a user reports a failure, do not repeat that method and call it fixed.
3. After a failed/flagged embed, try one supported native preview or browser screenshot route. Show readable artwork without menus, login forms, or account details. Follow browser screenshot instructions. Embed a local screenshot in final Markdown only if the runtime actually returns or permits saving a readable deliverable; do not invent paths.
4. A screenshot emitted only in tool output is a tool preview, not proof of an image embedded in the final answer. If no final-image mechanism is available, use source links in the final text and state the limitation once.
5. If all supported image delivery fails, give links with one sentence such as “이 환경에서는 본문 이미지 표시를 확인하지 못해서 출처 링크로 정리했어.” Do not include broken image placeholders.

The host may enforce unverified-image warnings. A skill cannot remove those or certify them away. Do not bypass URL safety through downloading, proxying, changing hosts, or URL-variant retries. A documented browser screenshot preview does not establish approval for a direct image embed.

## Card template

```text
[actual supported image]
ref-01 · 짧은 제목
출처: [Pinterest](actual opened pin URL)
```

The bracketed image is a template instruction, never literal output. Do not print “[image]”, a preview handle, test ID, or nonexistent path as if it were media. For tool-free evaluation, describe intended media delivery only in evaluator notes.

Default cards show only image, title/ID, and source. A creator is not a source link. Original-project links must be actual opened pages. For multi-work pages identify the specific work in the title or source label.

Do not add observations, recommendation reasoning, creator names, inspection badges, or a concluding design recipe unless requested. Exclude meaningful conflicts; mark an adjacent-field reference with a short title suffix. Missing creator provenance needs no caveat.

## Evidence boundaries

| Fact | Evidence | Does not prove |
| --- | --- | --- |
| Image inspected | Pixels seen at useful resolution | User sees the image |
| Source known | Specific pin/project opened | Creator identity or usage permission |
| Tool preview returned | Actual image data emitted | Final answer displays it |
| Final image emitted | Actual supported final-response image included | User client rendered it |
| User display confirmed | User confirmation or observation of that output surface | Future outputs always render |

User-reported broken images override earlier assumptions. Record the method as failed and use the supported fallback. Do not ask the user to confirm every image; avoid unsupported success claims instead.
