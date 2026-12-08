import base64
import copy
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


CHECKER = Path(__file__).resolve().parents[1] / "scripts" / "check_references.py"
PNG = base64.b64decode(
    "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mP8/x8AAwMCAO+j6WQAAAAASUVORK5CYII="
)


def sample():
    return {
        "schema_version": 2,
        "brief_version": 1,
        "original_request": "독립서점 여름 포스터",
        "conditions": [],
        "references": [{
            "id": "ref-01", "project_key": "project-01",
            "title": "모의 포스터", "title_origin": "descriptive",
            "source_url": "https://www.pinterest.com/pin/100000000000000001/",
            "source_kind": "secondary", "original_url": None,
            "image_locator": "main pin image",
            "inspection": {"page_opened": True, "image_seen": True, "evidence": "fixture pixels"},
            "presentation": {"method": "browser_screenshot", "tool_preview_returned": True,
                             "final_image_emitted": None, "user_display": "unknown",
                             "display_evidence": None, "failure_reason": None},
            "fit": "direct", "roles": ["palette"], "observations": [], "mismatches": [],
            "rights": {"status": "unknown", "evidence_url": None},
        }],
        "selection": [{"reference_id": "ref-01", "roles": ["palette"], "selected_by": "user"}],
        "feedback_history": [],
        "handoff": {"mode": "text_only", "image_files": [], "target_ai": None},
        "limitations": ["Offline fixture; not actual research."],
    }


class CheckReferencesTests(unittest.TestCase):
    def run_check(self, data, files=None):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            for name, content in (files or {}).items():
                (root / name).write_bytes(content)
            path = root / "references.json"
            path.write_text(json.dumps(data, ensure_ascii=False))
            before = path.read_bytes()
            result = subprocess.run([sys.executable, str(CHECKER), str(path)], capture_output=True, text=True)
            self.assertEqual(path.read_bytes(), before, "checker must be read-only")
            self.assertIn(result.returncode, (0, 1), result.stderr)
            return result.returncode, json.loads(result.stdout)

    def assert_invalid(self, data, error_field, files=None):
        code, report = self.run_check(data, files)
        self.assertEqual(code, 1)
        self.assertFalse(report["ok"])
        self.assertTrue(any(error_field in item for item in report["errors"]), report)

    def test_text_only_with_secondary_source_and_unknown_display_is_valid(self):
        code, report = self.run_check(sample())
        self.assertEqual((code, report), (0, {"ok": True, "errors": []}))

    def test_empty_requirements_only_export_is_valid(self):
        data = sample()
        data["references"] = []
        data["selection"] = []
        self.assertEqual(self.run_check(data)[0], 0)

    def test_unseen_candidate_can_be_logged_without_inventing_roles(self):
        data = sample()
        data["selection"] = []
        ref = data["references"][0]
        ref["roles"] = []
        ref["fit"] = "unknown"
        ref["inspection"] = {"page_opened": True, "image_seen": False, "evidence": None}
        ref["image_locator"] = None
        self.assertEqual(self.run_check(data)[0], 0)

    def test_version_bool_is_not_integer_version(self):
        data = sample()
        data["brief_version"] = True
        self.assert_invalid(data, "brief_version")

    def test_duplicate_reference_id_is_rejected(self):
        data = sample()
        data["references"].append(copy.deepcopy(data["references"][0]))
        self.assert_invalid(data, "references[1].id")

    def test_unknown_selection_id_is_rejected(self):
        data = sample()
        data["selection"][0]["reference_id"] = "ref-99"
        self.assert_invalid(data, "selection[0].reference_id")

    def test_duplicate_selection_and_unknown_role_are_rejected(self):
        data = sample()
        data["selection"].append(copy.deepcopy(data["selection"][0]))
        data["selection"][0]["roles"] = ["everything"]
        self.assert_invalid(data, "selection")

    def test_unseen_or_conflicting_reference_is_not_selected(self):
        for field in ("unseen", "conflict"):
            with self.subTest(field=field):
                data = sample()
                if field == "unseen":
                    data["references"][0]["inspection"]["image_seen"] = False
                else:
                    data["references"][0]["fit"] = "conflict"
                self.assert_invalid(data, "selection[0]")

    def test_shortlist_rejects_duplicate_project_but_candidate_registry_allows_it(self):
        data = sample()
        second = copy.deepcopy(data["references"][0])
        second["id"] = "ref-02"
        data["references"].append(second)
        self.assertEqual(self.run_check(data)[0], 0)
        data["shortlist"] = ["ref-01", "ref-02"]
        self.assert_invalid(data, "shortlist")

    def test_source_credentials_and_local_addresses_are_rejected(self):
        for url in ("https://token@example.org/project", "http://localhost/work", "http://127.0.0.1/work", "file:///tmp/work", "https://[::1]/work"):
            with self.subTest(url=url):
                data = sample()
                data["references"][0]["source_url"] = url
                self.assert_invalid(data, "source_url")

    def test_display_confirmation_requires_evidence(self):
        data = sample()
        data["references"][0]["presentation"]["user_display"] = "confirmed"
        self.assert_invalid(data, "display_evidence")

    def test_link_only_cannot_claim_image_output(self):
        data = sample()
        data["references"][0]["presentation"]["method"] = "link_only"
        self.assert_invalid(data, "presentation")

    def test_link_only_cannot_claim_confirmed_image_display(self):
        data = sample()
        data["references"][0]["presentation"] = {
            "method": "link_only", "tool_preview_returned": False,
            "final_image_emitted": False, "user_display": "confirmed",
            "display_evidence": "user confirms an image", "failure_reason": None,
        }
        self.assert_invalid(data, "presentation")

    def test_text_only_cannot_include_files(self):
        data = sample()
        data["handoff"]["image_files"] = [{"reference_id": "ref-01", "path": "poster.png"}]
        self.assert_invalid(data, "handoff.image_files")

    def attachment(self):
        data = sample()
        data["handoff"] = {"mode": "images_attached", "target_ai": None,
                           "image_files": [{"reference_id": "ref-01", "path": "poster.png"}]}
        data["references"][0]["rights"] = {"status": "permitted", "evidence_url": "https://example.org/license"}
        return data

    def test_actual_permitted_png_attachment_is_valid(self):
        self.assertEqual(self.run_check(self.attachment(), {"poster.png": PNG})[0], 0)

    def test_attachment_missing_or_wrong_header_is_rejected(self):
        for files in ({}, {"poster.png": b"not an image"}):
            with self.subTest(files=bool(files)):
                self.assert_invalid(self.attachment(), "handoff.image_files[0].path", files)

    def test_unknown_rights_block_attachment_not_text_reference(self):
        data = self.attachment()
        data["references"][0]["rights"]["status"] = "unknown"
        self.assert_invalid(data, "rights", {"poster.png": PNG})

    def test_attachment_path_cannot_escape_export_directory(self):
        for path in ("../outside.png", "/tmp/outside.png"):
            with self.subTest(path=path):
                data = self.attachment()
                data["handoff"]["image_files"][0]["path"] = path
                self.assert_invalid(data, "handoff.image_files[0].path")

    def test_feedback_must_reference_existing_id_and_version(self):
        data = sample()
        data["feedback_history"] = [{"reference_id": "ref-99", "brief_version": 2,
                                     "element": "palette", "sentiment": "positive",
                                     "evidence_origin": "user_report", "evidence": "색감 좋아",
                                     "before": None, "after": {}}]
        self.assert_invalid(data, "feedback_history[0]")

    def test_non_object_input_is_reported_not_crashed(self):
        self.assert_invalid([], "root")

    def test_bad_json_uses_exit_2_and_does_not_dump_content(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "invalid.json"
            path.write_text('{"private text": THIS_IS_NOT_JSON}')
            result = subprocess.run([sys.executable, str(CHECKER), str(path)], capture_output=True, text=True)
            self.assertEqual(result.returncode, 2)
            report = json.loads(result.stdout)
            self.assertFalse(report["ok"])
            self.assertNotIn("private text", result.stdout + result.stderr)

    def test_oversized_integer_parse_error_uses_json_and_exit_2(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "largeint.json"
            path.write_text('{"brief_version":' + '9' * 5000 + '}')
            result = subprocess.run([sys.executable, str(CHECKER), str(path)], capture_output=True, text=True)
            self.assertEqual(result.returncode, 2)
            self.assertFalse(json.loads(result.stdout)["ok"])
            self.assertNotIn("Traceback", result.stderr)

    def test_missing_argument_uses_json_and_exit_2(self):
        result = subprocess.run([sys.executable, str(CHECKER)], capture_output=True, text=True)
        self.assertEqual(result.returncode, 2)
        self.assertFalse(json.loads(result.stdout)["ok"])

    def test_symlink_attachment_cannot_escape_directory(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            export = root / "export"
            export.mkdir()
            (root / "outside.png").write_bytes(PNG)
            (export / "poster.png").symlink_to(root / "outside.png")
            path = export / "references.json"
            path.write_text(json.dumps(self.attachment()))
            result = subprocess.run([sys.executable, str(CHECKER), str(path)], capture_output=True, text=True)
            self.assertEqual(result.returncode, 1)
            self.assertTrue(any("inside the export directory" in s for s in json.loads(result.stdout)["errors"]))


if __name__ == "__main__":
    unittest.main()
