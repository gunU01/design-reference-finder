"""Read-only consistency checks for output-contract v2; no network requests."""

import argparse
import ipaddress
import json
from pathlib import Path, PureWindowsPath
from urllib.parse import urlsplit


ROLES = ("palette", "typography", "layout", "texture", "mood")


def public_url(value):
    if not isinstance(value, str) or any(c.isspace() or ord(c) < 32 for c in value):
        return False
    try:
        url = urlsplit(value)
        host = (url.hostname or "").lower().rstrip(".")
        url.port  # Reject malformed ports as well as malformed host syntax.
        if url.scheme not in ("http", "https") or not host or url.username is not None or url.password is not None:
            return False
        if any(c in host for c in ("%", "\\", "/")) or host == "localhost" or host.endswith((".localhost", ".local")):
            return False
        try:
            return ipaddress.ip_address(host).is_global
        except ValueError:
            return "." in host and not host.replace(".", "").isdigit()
    except ValueError:
        return False


def validate_record(data, directory):
    errors = []

    def error(path, message):
        errors.append(f"{path}: {message}")

    def text(value, path):
        if not isinstance(value, str) or not value.strip():
            error(path, "must be a nonempty string")
            return False
        return True

    def url(value, path, optional=False):
        if optional and value is None:
            return
        if not public_url(value):
            error(path, "must be an HTTP(S) public source URL without credentials")

    def roles(value, path, allow_empty=False):
        if not isinstance(value, list) or (not value and not allow_empty):
            error(path, "must be a nonempty list of reference roles")
        elif any(not isinstance(v, str) or v not in ROLES for v in value):
            error(path, "contains an unsupported role")
        elif len(set(value)) != len(value):
            error(path, "contains duplicate roles")

    def object_at(value, path):
        if not isinstance(value, dict):
            error(path, "must be an object")
            return {}
        return value

    if not isinstance(data, dict):
        return ["root: must be an object"]
    if type(data.get("schema_version")) is not int or data["schema_version"] != 2:
        error("schema_version", "must be integer 2")
    version = data.get("brief_version")
    if type(version) is not int or version < 1:
        error("brief_version", "must be a positive integer")
        version = 0
    text(data.get("original_request"), "original_request")
    arrays = {}
    for key in ("conditions", "references", "selection", "feedback_history", "limitations"):
        value = data.get(key)
        if not isinstance(value, list):
            error(key, "must be a list")
            value = []
        arrays[key] = value
    for index, item in enumerate(arrays["conditions"]):
        path = f"conditions[{index}]"
        item = object_at(item, path)
        for key in ("field", "value", "evidence"):
            text(item.get(key), f"{path}.{key}")
        if item.get("origin") not in ("explicit", "inferred"):
            error(f"{path}.origin", "must be explicit or inferred")
        if type(item.get("required")) is not bool:
            error(f"{path}.required", "must be boolean")
    for index, item in enumerate(arrays["limitations"]):
        text(item, f"limitations[{index}]")

    references = {}
    for index, raw in enumerate(arrays["references"]):
        path = f"references[{index}]"
        item = object_at(raw, path)
        ref_id = item.get("id")
        if text(ref_id, f"{path}.id"):
            if ref_id in references:
                error(f"{path}.id", "duplicate reference ID")
            else:
                references[ref_id] = item
        for key in ("project_key", "title"):
            text(item.get(key), f"{path}.{key}")
        if item.get("title_origin") not in ("source", "descriptive"):
            error(f"{path}.title_origin", "unsupported title origin")
        if item.get("source_kind") not in ("original", "secondary", "unknown"):
            error(f"{path}.source_kind", "unsupported source kind")
        for key in ("source_url", "original_url", "discovered_url"):
            url(item.get(key), f"{path}.{key}", optional=True)
        if item.get("fit") not in ("direct", "adjacent", "conflict", "unknown"):
            error(f"{path}.fit", "unsupported fit")
        roles(item.get("roles"), f"{path}.roles", allow_empty=True)
        inspection = object_at(item.get("inspection"), f"{path}.inspection")
        for key in ("page_opened", "image_seen"):
            if type(inspection.get(key)) is not bool:
                error(f"{path}.inspection.{key}", "must be boolean")
        if inspection.get("page_opened") is True and not item.get("source_url"):
            error(f"{path}.source_url", "opened page requires its source URL")
        if inspection.get("image_seen") is True:
            text(item.get("image_locator"), f"{path}.image_locator")
            text(inspection.get("evidence"), f"{path}.inspection.evidence")
        for key in ("observations", "mismatches"):
            if not isinstance(item.get(key), list):
                error(f"{path}.{key}", "must be a list")
        if inspection.get("image_seen") is not True and item.get("observations"):
            error(f"{path}.observations", "unseen images cannot have visual observations")
        display = object_at(item.get("presentation"), f"{path}.presentation")
        if display.get("method") not in ("native_preview", "browser_screenshot", "remote_embed", "link_only"):
            error(f"{path}.presentation.method", "unsupported delivery method")
        for key in ("tool_preview_returned", "final_image_emitted"):
            if key not in display or (display[key] is not None and type(display[key]) is not bool):
                error(f"{path}.presentation.{key}", "must be boolean or null")
        if display.get("user_display") not in ("unknown", "confirmed", "failed"):
            error(f"{path}.presentation.user_display", "unsupported display state")
        if display.get("user_display") == "confirmed":
            text(display.get("display_evidence"), f"{path}.presentation.display_evidence")
        if display.get("method") == "link_only" and any(display.get(k) is not False for k in ("tool_preview_returned", "final_image_emitted")):
            error(f"{path}.presentation", "link_only requires both image-output fields to be false")
        if display.get("method") == "link_only" and display.get("user_display") == "confirmed":
            error(f"{path}.presentation", "link_only cannot confirm image display for this delivery")
        rights = object_at(item.get("rights"), f"{path}.rights")
        if rights.get("status") not in ("unknown", "restricted", "permitted"):
            error(f"{path}.rights.status", "unsupported rights state")
        url(rights.get("evidence_url"), f"{path}.rights.evidence_url", optional=rights.get("status") != "permitted")

    def eligible(ref_id, path):
        item = references.get(ref_id) if isinstance(ref_id, str) else None
        if item is None:
            error(path, "unknown reference ID")
            return None
        inspection = item.get("inspection")
        if not isinstance(inspection, dict) or inspection.get("page_opened") is not True or inspection.get("image_seen") is not True:
            error(path, "recommended/selected reference needs opened source and inspected image")
        if item.get("fit") not in ("direct", "adjacent"):
            error(path, "recommended/selected reference must have direct or adjacent fit")
        return item

    selected = set()
    for index, raw in enumerate(arrays["selection"]):
        path = f"selection[{index}]"
        item = object_at(raw, path)
        ref_id = item.get("reference_id")
        if eligible(ref_id, f"{path}.reference_id") is not None:
            if ref_id in selected:
                error(f"{path}.reference_id", "duplicate selection")
            selected.add(ref_id)
        roles(item.get("roles"), f"{path}.roles")
        if item.get("selected_by") not in ("user", "assistant_proposal"):
            error(f"{path}.selected_by", "unsupported selection origin")
    if "shortlist" in data:
        shortlist = data["shortlist"]
        if not isinstance(shortlist, list):
            error("shortlist", "must be a list of reference IDs")
        else:
            seen_ids, seen_projects = set(), set()
            for index, ref_id in enumerate(shortlist):
                path = f"shortlist[{index}]"
                item = eligible(ref_id, path)
                if item is not None:
                    project = item.get("project_key")
                    if ref_id in seen_ids:
                        error(path, "duplicate shortlist reference")
                    if isinstance(project, str):
                        if project in seen_projects:
                            error(path, "duplicate shortlist project")
                        seen_projects.add(project)
                    seen_ids.add(ref_id)
    previous_version = 0
    for index, raw in enumerate(arrays["feedback_history"]):
        path = f"feedback_history[{index}]"
        item = object_at(raw, path)
        ref_id = item.get("reference_id")
        if not isinstance(ref_id, str) or ref_id not in references:
            error(f"{path}.reference_id", "unknown reference ID")
        revision = item.get("brief_version")
        if type(revision) is not int or not 1 <= revision <= version or revision < previous_version:
            error(f"{path}.brief_version", "must be ordered and within current brief version")
        else:
            previous_version = revision
        if item.get("element") not in ROLES:
            error(f"{path}.element", "unsupported reference element")
        if item.get("sentiment") not in ("positive", "negative"):
            error(f"{path}.sentiment", "unsupported sentiment")
        if item.get("evidence_origin") != "user_report":
            error(f"{path}.evidence_origin", "must be user_report")
        text(item.get("evidence"), f"{path}.evidence")
        for key in ("before", "after"):
            if key not in item or (item[key] is not None and not isinstance(item[key], dict)):
                error(f"{path}.{key}", "must be an object or null")

    handoff = object_at(data.get("handoff"), "handoff")
    mode, files = handoff.get("mode"), handoff.get("image_files")
    if mode not in ("text_only", "images_attached"):
        error("handoff.mode", "unsupported handoff mode")
    if not isinstance(files, list):
        error("handoff.image_files", "must be a list")
        files = []
    if mode == "text_only" and files:
        error("handoff.image_files", "text_only must have no image files")
    if mode == "images_attached" and not files:
        error("handoff.image_files", "images_attached requires actual files")
    seen_paths = set()
    for index, raw in enumerate(files):
        path = f"handoff.image_files[{index}]"
        item = object_at(raw, path)
        ref_id = item.get("reference_id")
        reference = eligible(ref_id, f"{path}.reference_id")
        if not isinstance(ref_id, str) or ref_id not in selected:
            error(f"{path}.reference_id", "attachment must belong to a selected reference")
        if reference is not None:
            rights = reference.get("rights")
            if not isinstance(rights, dict) or rights.get("status") != "permitted" or not public_url(rights.get("evidence_url")):
                error(f"{path}.rights", "attachment needs permitted use with a source for the permission")
        name = item.get("path")
        if not text(name, f"{path}.path"):
            continue
        try:
            base = Path(directory).resolve()
            candidate = (base / name).resolve()
            if Path(name).is_absolute() or PureWindowsPath(name).is_absolute() or not candidate.is_relative_to(base):
                error(f"{path}.path", "must stay inside the export directory")
                continue
            if candidate in seen_paths:
                error(f"{path}.path", "duplicate attachment path")
            seen_paths.add(candidate)
            with candidate.open("rb") as stream:
                head = stream.read(12)
            valid = (candidate.suffix.lower() == ".png" and head.startswith(b"\x89PNG\r\n\x1a\n")) or (candidate.suffix.lower() in (".jpg", ".jpeg") and head.startswith(b"\xff\xd8\xff")) or (candidate.suffix.lower() == ".gif" and head.startswith((b"GIF87a", b"GIF89a"))) or (candidate.suffix.lower() == ".webp" and head[:4] == b"RIFF" and head[8:12] == b"WEBP")
            if not valid:
                error(f"{path}.path", "needs a PNG, JPEG, GIF, or WebP file with a matching header")
        except (OSError, ValueError, RuntimeError):
            error(f"{path}.path", "image file cannot be read")
    return errors


class JsonArgumentParser(argparse.ArgumentParser):
    def error(self, message):
        print(json.dumps({"ok": False, "errors": ["arguments: expected one path to references.json; use --help for usage"]}))
        raise SystemExit(2)


def bounded_int(value):
    if len(value.lstrip("-")) > 128:
        raise ValueError("integer exceeds supported JSON precision")
    return int(value)


def main():
    parser = JsonArgumentParser(description=__doc__)
    parser.add_argument("record", type=Path, help="path to references.json")
    args = parser.parse_args()
    try:
        data = json.loads(args.record.read_text(encoding="utf-8"), parse_int=bounded_int)
    except (OSError, UnicodeError):
        print(json.dumps({"ok": False, "errors": ["record: cannot read UTF-8 JSON file"]}))
        return 2
    except json.JSONDecodeError as exc:
        print(json.dumps({"ok": False, "errors": [f"record: invalid JSON at line {exc.lineno}, column {exc.colno}"]}))
        return 2
    except (ValueError, RecursionError):
        print(json.dumps({"ok": False, "errors": ["record: JSON exceeds supported numeric or nesting limits"]}))
        return 2
    errors = validate_record(data, args.record.parent)
    print(json.dumps({"ok": not errors, "errors": errors}, ensure_ascii=False))
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
