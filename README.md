# Design Reference Studio

A Codex skill for finding real poster and UI/UX references and applying them to a design draft.

Describe your project or the look you want. The skill returns reference images with source links and can propose a layout, generate a draft, or make a targeted revision on request. Poster work focuses on the subject, typography, and composition, with attention to Hangul when the brief calls for it. UI/UX work focuses on the user task and how the interface behaves.

Current skill version is **v0.8.0**. Run it with **`$design-reference-studio`**. This README is maintained on `main`.

[Quick start](#quick-start) · [Poster example](#poster-example) · [Recommended models](#recommended-model) · [Workflow](#workflow) · [Installation](#installation) · [Troubleshooting](#troubleshooting) · [Latest release](https://github.com/gunU01/design-reference-studio/releases/latest)

<a id="quick-start"></a>
## Quick start

Paste this into Codex.

```text
$skill-installer
Install the design-reference-studio skill from
https://github.com/gunU01/design-reference-studio/tree/main/plugins/design-reference-studio/skills/design-reference-studio
If it is already installed, compare the files and versions and preserve my local changes.
```

Once installed, open a new chat and run:

```text
$design-reference-studio
```

If your request leaves the design area open, the skill asks you to choose between **Poster** and **UI/UX**. It starts immediately when the brief specifies one. If the skill is missing from the list, open a new chat or restart Codex.

<a id="poster-example"></a>
## Poster example · After the Last Bus

<img src="docs/images/last-bus-poster.jpg" width="400" alt="Portrait poster with a handwritten Korean title on torn paper above an empty bus shelter and a lane after a summer rain">

**Example prompt**

```text
$design-reference-studio
Design a poster for an independent film screening using the attached poster as a visual reference.
Show an empty bus shelter from across the road on a summer night just after the rain.
Use deep teal and wet asphalt gray. The only text should be “막차가 지난 자리”.
```

ImageGen received the attached reference image. The draft borrows the way handwritten lettering sits on paper that meets the scene below. Here, a torn bus ticket gives way to a summer-night street and an empty shelter. [Reference poster for *Moonlit Winter*](https://magazine.beattitude.kr/visual-portfolio/parksiiyoung/#:~:text=윤희에게)

<a id="capabilities"></a>
## What the skill does

| Task | What you get |
| --- | --- |
| Find poster references | Published work to study for subject, composition, color, typography, and materials |
| Find UI/UX references | Real interfaces and sources relevant to a user task, screen structure, or interaction pattern |
| Plan how to apply references | Specific elements to borrow, where to use them, and what each should accomplish |
| Generate an image draft | A draft on request when the environment provides image generation |
| Make a targeted revision | An edit with explicit instructions for what to change and what to preserve |
| Review a design | Visible issues, where they occur, and the smallest correction that addresses them |
| Export a brief for another AI | Requirements, selected references, and sources in Markdown or JSON |
| Produce specialized outputs | Access to browser, Figma, or implementation workflows when suitable tools are available |

A typical set contains three references, each with an image, a short title or ID, and a source link. The skill returns fewer when fewer fit. Ask for detailed selection notes or a comparison table if you need them.

The skill uses the tools available in your Codex environment. Web search, crawling, and image generation depend on that environment. Access and billing follow the tool or service you use.

<a id="recommended-model"></a>
## Recommended models

Start with **GPT-6.2 Sol at Medium reasoning** for finding and comparing references, planning a draft, and making routine revisions.

| Task | Suggested setting | When to use it |
| --- | --- | --- |
| Research, application plans, and routine edits | **GPT-6.2 Sol · Medium** | Most searches and design decisions across several sources |
| Complex UI tasks, conflicting constraints, or detailed critiques | GPT-6.2 Astra · High | Tasks with more dependencies or decisions to evaluate |
| Small, well-defined edits | GPT-6.2 Sol · Low | A short follow-up with clear instructions on what to preserve |

These recommendations follow OpenAI's guidance for general and complex Codex work. At Standard speed, OpenAI lists a lower per-token credit rate for Sol than for Astra. Total usage depends on input images, search results, chat length, and the number of drafts.

Choose a model in the Codex app or use `/model` in the CLI. Available models and reasoning levels depend on your plan, client, and workspace policy. Image generation and editing use the image tools exposed by the host, which select their own image model.

Model guidance checked December 8, 2026. [Codex model documentation](https://learn.chatgpt.com/docs/models?surface=cli) · [OpenAI model selection guide](https://developers.openai.com/api/docs/guides/model-selection)

<a id="requirements"></a>
## Requirements

| Feature | Requires | Fallback |
| --- | --- | --- |
| Real references | Codex web search and tools for inspecting pages and images | Provide source links or search terms with any access limits |
| Images in chat | Image display supported by the host | Try a supported preview or screenshot, then provide the source link |
| Image generation and editing | An available image tool | Return the application plan and prompt |
| JSON validation | Python 3.9 or later | Install Python to run the checker |
| Local UI guidance | Python and a separate UI UX Pro Max installation | Continue with normal reference discovery |
| Verification of live UI behavior | An accessible target and a permitted browser tool | Report what the documentation supports and what remains unverified |
| Editable Figma output | The relevant Figma tools and access to the file | Check the required setup and available output options |

The included Python scripts use only the standard library and require no `OPENAI_API_KEY`. Search and image tools follow their own authentication, billing, and usage limits. Pinterest may require sign-in or limit access.

<a id="installation"></a>
## Installation

Choose either a personal skill installation or a plugin installation. Installing both can expose two versions to the same client.

### 1. Ask Codex to install it

Use the `$skill-installer` prompt in [Quick start](#quick-start). The skill lives in this folder:

```text
plugins/design-reference-studio/skills/design-reference-studio
```

Install the entire folder, including `references`, `scripts`, `tests`, and `agents`. The location depends on your client and settings. Common locations include `$CODEX_HOME/skills` and `~/.codex/skills`. Ask Codex to identify the active skills directory if your setup differs.

### 2. Install from a release ZIP

1. Download the ZIP asset from the [latest release](https://github.com/gunU01/design-reference-studio/releases/latest).
2. Extract it and give Codex the path to the extracted folder.
3. Use this prompt.

```text
Install plugins/design-reference-studio/skills/design-reference-studio from the
extracted folder as a personal Codex skill.
If a version is already installed, compare the files and back up my changes.
```

The ZIP is a snapshot of the release. The current README and installation instructions live on `main`.

### 3. Install as a Codex CLI plugin

On Codex CLI versions that support plugins, add this repository as a marketplace.

```bash
codex plugin marketplace add gunU01/design-reference-studio
codex plugin add design-reference-studio@design-reference-studio-community
codex plugin list
```

The commands were checked against local CLI help when documented. Installation coverage varies by client and administrative policy. If `plugin` is unavailable, install the personal skill or consult your client's documentation.

The marketplace and plugin manifests are in `.agents/plugins/marketplace.json` and `plugins/design-reference-studio/plugin.json`. You can add the marketplace directly from this repository.

### Migrate from the previous name

The skill was previously called `design-reference-finder`. The current command is `$design-reference-studio`.

```text
Compare my existing design-reference-finder skill with design-reference-studio.
Back up my local edits, preserve the changes I need, and migrate to the new name.
Keep a single installation under the new name.
```

Compare the files before each update. If the installer rejects an existing folder, ask Codex to compare, back up, and migrate it before removing anything.

<a id="workflow"></a>
## Workflow

```mermaid
flowchart TD
    A[User request] --> B{Is the design area clear?}
    B -->|No| C[Ask for Poster or UI/UX]
    B -->|Yes| D[Record the brief]
    C --> D
    D --> E[Read the relevant design guidance]
    E --> F[Search, open sources, and inspect images]
    F --> G[Select up to three references by default]
    G --> H{What did the user request?}
    H -->|References only| I[Deliver the result]
    H -->|Application or draft| J[Map reference elements to the design]
    J --> K[Generate or edit on request]
    K --> L[Review against the brief]
    L -->|Core issue| M[Make one targeted correction and review again]
    M --> I
    L -->|Requirements met or limits documented| I
    H -->|Export| N[Validate the output contract]
    N --> I
```

### Brief and edit scope

For a poster draft, choose one primary visual reference to establish how the title, subject, and background work together. Use an image the user provided for that direction when available. Add up to two supporting references for specific gaps. Pass the primary image to the generator when it accepts visual references. If only text is supported, describe the layout and tell the user. Review the draft and reference at comparable sizes to see which relationships carried through.

| Field | Meaning |
| --- | --- |
| `mode`, `goal` | Poster or UI/UX, and the intended outcome |
| `must` | The core subject or task and any fixed requirements |
| `flexible` | Details that can change, such as framing or lighting |
| `avoid` | Elements to exclude |
| `change`, `preserve`, `allowed` | What to edit, what to keep, and the smallest acceptable changes |

Review tracks the original conditions as `met`, `failed`, or `unknown`. Details that are invisible or beyond the available tools stay `unknown`. The working state stays in the chat by default.

### Token use and workload

- Read only the guidance for the current design area and stage.
- Start with up to two search queries and six candidates to find up to three suitable references.
- Run one targeted round of up to two additional queries if a core requirement is still uncovered.
- Generate one draft when requested. Allow one automatic correction for a core issue by default.
- Reuse the existing image and references for a targeted edit.

The user's requested scope takes priority. These defaults guide the workflow. The host may impose its own token and tool-call limits. Token use and cost savings have yet to be benchmarked.

<a id="integrations"></a>
## Optional workflows

| Feature | When to use it | Scope |
| --- | --- | --- |
| Poster composition | Applying references or creating a poster draft | Primary reference selection, title and background placement, image input, and comparison |
| Visual critique | Reviewing a draft or edit, or when a critique is requested | Up to three visible issues with evidence and a minimal correction |
| UI UX Pro Max lookup | Looking for guidance on a UI task or pattern | An adapter for an existing installation |
| Browser verification | Establishing what a live interface actually does | Browser interaction through tools the host permits |
| Editable Figma output | When an editable screen is requested | Available Figma tools and skills |

This skill adapts selected ideas from Impeccable, UI UX Pro Max, and canvas-design into short guidance files. The package contains its own instructions and adapters. Impeccable's full critique and detector tools, automated accessibility certification, and automated Hangul typesetting are outside its scope. Figma workflows use separately available tools under their own terms. [Integration sources and commits](plugins/design-reference-studio/skills/design-reference-studio/references/integration-sources.md)

### UI UX Pro Max lookup

The adapter requires a separate installation of UI UX Pro Max. Follow that project's Codex installation instructions. The ordinary reference workflow works without the adapter. [UI UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill)

From the repository root, check the integration with this command.

```bash
python3 plugins/design-reference-studio/skills/design-reference-studio/scripts/lookup_ui_guidance.py \
  "<query>" --domain ux
```

If the skill is installed in a custom location, provide the path.

```bash
python3 plugins/design-reference-studio/skills/design-reference-studio/scripts/lookup_ui_guidance.py \
  "<query>" --domain ux \
  --skill-dir /absolute/path/to/ui-ux-pro-max
```

Replace `<query>` with the UI task or problem you want to investigate. Available domains are `ux`, `product`, `style`, `color`, and `typography`. The adapter checks known project and user skill paths and returns up to three results. It may shorten long results to limit context use. It reads guidance on demand and leaves design-system creation to the caller.

| Result | How to handle it |
| --- | --- |
| `ok` | Check that the guidance fits the task and platform before applying it. |
| `empty` | Try one narrower query if useful, then continue normal discovery. |
| `unavailable` | Continue normal discovery if the dependency is missing or inaccessible. |
| `error` | Continue normal discovery after a timeout, execution failure, or format error. |
| `truncated: true` | Use the visible guidance and treat the omitted portion as unknown. |

Lookup failures are reported as JSON with exit code `0`, so callers must read `status`. Invalid CLI arguments can still produce an argparse error. Treat lookup results as guidance. Product images and observed behavior need their own sources.

<a id="limitations"></a>
## Verification and limits

- A reference counts as inspected after the actual source page and image have been opened. A search result title or image URL is only a lead.
- Source links point to the pin or project page that was inspected. Author attribution and reuse permissions require separate checks.
- Image inspection, preview delivery, and successful display to the user are separate steps. The host controls image warnings and access.
- Draft review covers copy, composition, and the requested elements to preserve. Exact perspective and pixel-level preservation require separate verification.
- Raster UI drafts are visual concepts. Functionality, editable Figma output, accessibility, and usability require their own checks or workflows.
- A publicly visible image may still have restrictions on attachment or redistribution. Record whether the target AI actually received the image.

<a id="troubleshooting"></a>
## Troubleshooting

| Symptom | What to check |
| --- | --- |
| The skill is missing | Start a new chat or restart Codex, then check the install path and the name in `SKILL.md`. |
| The old name still appears | Check for a duplicate `design-reference-finder` installation. Compare the files and back up local edits before migrating. |
| Images fail to display in chat | Try a supported preview or screenshot. Use a source link if the preview still fails. |
| Pinterest blocks the search | Check the access restriction and continue with another public source. |
| No image draft is generated | Check whether the host provides an image tool. If it does not, ask for the application plan and prompt. |
| UI guidance returns `unavailable` | Check whether the optional dependency is installed. Provide the full path if it uses a custom location. |
| UI guidance is off-topic | Focus the query on one task and specify the domain. Use only the results that fit. |
| Figma output is unavailable | Check the tool connection, file access, and any design-system requirements for the chosen workflow. |
| JSON validation fails | Fix the reported record using the available evidence. Keep image inspection and permissions unknown when you cannot establish them. |

<a id="structure"></a>
## Repository structure

```text
.agents/plugins/marketplace.json
plugins/design-reference-studio/
├── plugin.json
└── skills/design-reference-studio/
    ├── SKILL.md
    ├── agents/openai.yaml
    ├── references/
    │   ├── search-playbook.md
    │   ├── uiux.md
    │   ├── presentation.md
    │   ├── compose-and-draft.md
    │   ├── poster-composition.md
    │   ├── visual-review.md
    │   ├── ui-guidance.md
    │   ├── specialist-output.md
    │   ├── integration-sources.md
    │   └── output-contract.md
    ├── scripts/
    │   ├── check_references.py
    │   └── lookup_ui_guidance.py
    └── tests/
        ├── test_check_references.py
        └── test_lookup_ui_guidance.py
```

`SKILL.md` routes requests. The skill reads the relevant files in `references` as needed. The `scripts` directory contains the validators and lookup tools, and `tests` covers that code. The instructions are in English. The skill replies in the user's language.

<a id="development"></a>
## Development and testing

Run these commands from the repository root.

```bash
cd plugins/design-reference-studio/skills/design-reference-studio
python3 -m unittest discover -s tests -q
```

All **33 tests** passed for v0.7.0 on Python 3.11 and 3.15. The minimum runtime is Python 3.9. That test run covered the two versions listed above.

| Check | Coverage |
| --- | --- |
| Output-contract checker, 24 tests | IDs, selection state, inspection records, display status, attachment paths, and permission records |
| Optional lookup adapter, 9 tests | Missing dependency, path selection, results, errors, timeouts, and output size |
| Live lookup smoke test | Local lookup with a pinned version of the UI UX Pro Max code and data |
| Visual review | Compared existing drafts with their edits |
| Pending | End-to-end validation of the full image generation, browser, and Figma workflows, plus token and cost benchmarks |

To validate an exported JSON file, run this from the skill directory.

```bash
python3 scripts/check_references.py /absolute/path/to/references.json
```

`check_references.py` exits with `0` for valid records, `1` for contract violations, and `2` for CLI, file, or JSON read errors. It validates the records. Source authenticity, visual quality, actual rendering, and permission validity require separate checks. [Output contract](plugins/design-reference-studio/skills/design-reference-studio/references/output-contract.md)

When reporting a problem, include the prompt, environment, expected behavior, and actual behavior. Remove private project details and credentials. In a pull request, describe how the change preserves user requirements, limits guidance loading to the relevant steps, handles optional dependencies, and what you tested. [GitHub Issues](https://github.com/gunU01/design-reference-studio/issues)

<a id="license"></a>
## License and third-party material

The project's own code, skill instructions, documentation, and example files are available under the BSD Zero Clause License (0BSD). This grant also covers the project's own files in previously published release archives. You can use, copy, modify, and redistribute them for any purpose, including commercially, without an attribution requirement. [License text](LICENSE)

The integration notes list third-party sources, pinned commits, and what the skill uses from each. Check the relevant licenses, notices, and terms before copying or distributing third-party material. [Integration sources](plugins/design-reference-studio/skills/design-reference-studio/references/integration-sources.md)

Third-party reference images remain subject to their sources' rights and terms. The release archive contains the project's skill files. Private browser sessions, original images found through search, and private project records stay outside the archive.
