"""Protect catalog completeness, classification and evidence boundaries."""
from copy import deepcopy
import importlib.util
import json
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('build_integrations', ROOT / 'scripts/build_integrations.py')
builder = importlib.util.module_from_spec(spec)
spec.loader.exec_module(builder)


class IntegrationTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((ROOT / 'data/software-integrations.json').read_text())

    def test_every_entry_is_visible_once_with_its_source_and_type(self):
        output = builder.render(self.data)
        for entry in self.data['services']:
            self.assertEqual(output.count(f'id="service-{entry["id"]}"'), 1)
            self.assertIn(entry['source'], output)
        anchors = set(re.findall(r'<a id="([^"]+)"', output))
        for target in re.findall(r'\]\(#([^)]+)\)', output):
            self.assertIn(target, anchors)

    def test_duplicate_ids_and_urls_fail_instead_of_inflating_counts(self):
        duplicate = deepcopy(self.data)
        duplicate['services'].append(deepcopy(duplicate['services'][0]))
        with self.assertRaisesRegex(ValueError, 'duplicate id'):
            builder.render(duplicate)
        duplicate['services'][-1]['id'] = 'different-id'
        with self.assertRaisesRegex(ValueError, 'duplicate URL'):
            builder.render(duplicate)

    def test_bad_categories_types_dates_and_evidence_fail(self):
        for field, value in [('category', 'missing'), ('types', ['API']),
                             ('checked_at', 'tomorrow'), ('verification', '已实测')]:
            with self.subTest(field=field):
                invalid = deepcopy(self.data)
                invalid['services'][0][field] = value
                with self.assertRaises(ValueError):
                    builder.render(invalid)

    def test_reading_a_page_never_claims_runtime_acceptance(self):
        output = builder.render(self.data)
        self.assertIn('未逐项安装、登录或调用实测', output)
        self.assertIn('页面可读取不等于能力已验证', output)
        self.assertNotIn('所有服务已验证可用', output)

    def test_skill_only_and_directories_do_not_inflate_mcp_count(self):
        counts = builder.counts(self.data['services'])
        self.assertEqual(counts['MCP'], sum('MCP' in s['types'] for s in self.data['services']))
        self.assertEqual(counts['目录'], sum(s['types'] == ['目录'] for s in self.data['services']))
        only_skill = next(s for s in self.data['services'] if s['types'] == ['Skill'])
        self.assertEqual(builder.counts([only_skill])['MCP'], 0)


if __name__ == '__main__':
    unittest.main()
