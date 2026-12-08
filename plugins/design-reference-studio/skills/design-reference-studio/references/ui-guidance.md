# Optional UI guidance lookup

Read only when a UI task/pattern decision needs supporting guidance. These are local recommendations, not discovered reference artwork or proof of usability.

Use the bundled adapter with its absolute installed path, keeping cwd at the user's project:

```sh
python3 /absolute/skill/scripts/lookup_ui_guidance.py 'bulk edit validation' --domain ux
```

The adapter checks known local installations of UI UX Pro Max. If an installation was explicitly identified elsewhere, add `--skill-dir /actual/ui-ux-pro-max`. Do not invent that path or read the full foreign skill/CSV database. The supported domains are ux, product, style, color and typography. Choose one concern/domain; request no design-system generation or persistence.

Interpret the returned JSON:
- ok: verify up to three results against task/platform and user constraints before use.
- empty: at most one narrower query, then return to ordinary research.
- unavailable/error: continue ordinary research without automatic install, update or repeated environment repair. Mention the limitation only if it materially affects the requested result.
- truncated: important text may be missing; do not infer unseen guidance. Use it only when sufficient, otherwise exclude it or inspect the relevant installed source on demand.

The source path identifies the guidance provider, not a product/project image. Continue opening real reference pages and inspecting pixels. Never store a guidance row as an inspected artwork in references.json. Keep supplied brand choices; do not assume a stack, verified accessibility, or Hangul support from a palette/font suggestion.
