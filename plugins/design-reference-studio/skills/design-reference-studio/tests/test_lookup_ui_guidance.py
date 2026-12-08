import importlib.util
import json
from pathlib import Path
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / 'scripts' / 'lookup_ui_guidance.py'
spec = importlib.util.spec_from_file_location('lookup_ui_guidance', SCRIPT)
lookup = importlib.util.module_from_spec(spec)
spec.loader.exec_module(lookup)


class LookupTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)

    def backend(self, body):
        p = self.root / 'scripts' / 'search.py'
        p.parent.mkdir(exist_ok=True)
        p.write_text(body, encoding='utf-8')
        return self.root

    def test_missing_dependency_is_nonblocking(self):
        result = lookup.lookup('bulk edit', 'ux', roots=[self.root])
        self.assertEqual(result['status'], 'unavailable')
        self.assertEqual(result['results'], [])

    def test_explicit_missing_path_does_not_use_another_install(self):
        self.backend('raise SystemExit("must not run")')
        result = lookup.lookup('bulk edit', 'ux', skill_dir=self.root/'missing', roots=[self.root])
        self.assertEqual(result['status'], 'unavailable')

    def test_passes_query_as_data_and_caps_results(self):
        query = 'bulk edit; $(touch should-not-exist)'
        body = '''import argparse, json
p=argparse.ArgumentParser(); p.add_argument('query');p.add_argument('--domain');p.add_argument('--max-results');p.add_argument('--json',action='store_true');a=p.parse_args()
assert a.max_results=='3' and a.json
print(json.dumps({'domain':a.domain,'results':[{'title':a.query}]*5}))
'''
        result = lookup.lookup(query, 'ux', skill_dir=self.backend(body))
        self.assertEqual(result['status'], 'ok')
        self.assertEqual(len(result['results']), 3)
        self.assertEqual(result['results'][0]['title'], query)
        self.assertEqual(result['evidence'], 'local_guidance')
        self.assertFalse((self.root/'should-not-exist').exists())

    def test_domain_mismatch_is_not_accepted(self):
        root=self.backend("print('{\"domain\":\"color\",\"results\":[{\"x\":\"y\"}]}')")
        self.assertEqual(lookup.lookup('bulk edit','ux',skill_dir=root)['reason'],'domain_mismatch')

    def test_bad_json_and_backend_error_are_not_success(self):
        for body,reason in [("print('not json')",'invalid_response'),("print('{\"error\":\"missing data\"}')",'backend_error'),("raise SystemExit(1)",'backend_failed')]:
            with self.subTest(reason=reason):
                self.assertEqual(lookup.lookup('bulk edit','ux',skill_dir=self.backend(body))['reason'],reason)

    def test_empty_result_is_distinct(self):
        root=self.backend("print('{\"domain\":\"ux\",\"results\":[]}')")
        self.assertEqual(lookup.lookup('bulk edit','ux',skill_dir=root)['status'],'empty')

    def test_timeout_stops_lookup(self):
        root=self.backend('import time; time.sleep(2)')
        self.assertEqual(lookup.lookup('bulk edit','ux',skill_dir=root,timeout=.05)['reason'],'timeout')

    def test_oversized_fields_are_bounded_and_marked(self):
        payload={'domain':'ux','results':[{str(i):'x'*2000 for i in range(20)}]*10}
        root=self.backend('print('+repr(json.dumps(payload))+')')
        result=lookup.lookup('bulk edit','ux',skill_dir=root)
        self.assertTrue(result['truncated'])
        self.assertLess(len(json.dumps(result)),9000)

    def test_invalid_query_does_not_run_backend(self):
        root=self.backend('raise AssertionError("must not run")')
        self.assertEqual(lookup.lookup('', 'ux', skill_dir=root)['reason'],'invalid_query')

if __name__=='__main__':
    unittest.main()
