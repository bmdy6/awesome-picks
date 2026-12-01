"""Collection contracts: validation, complete output and navigation."""
from copy import deepcopy
from html import unescape
import importlib.util
from pathlib import Path
import re
import unittest

import yaml

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('build_readme', ROOT / 'scripts/build_readme.py')
builder = importlib.util.module_from_spec(spec)
spec.loader.exec_module(builder)


class CollectionTests(unittest.TestCase):
    def setUp(self):
        self.data = yaml.safe_load((ROOT / 'data/repos.yaml').read_text(encoding='utf-8'))

    def test_each_external_project_keeps_its_description_reason_and_status(self):
        output = builder.render(self.data)
        actual = {}
        for line in output.splitlines():
            match = re.match(r'^\| \[([^]]+)\]\(https://github.com/[^)]+\) \| (.*) \|$', line)
            if match is None:
                continue
            repo, body = match.groups()
            self.assertNotIn(repo, actual)
            actual[repo] = [unescape(part) for part in body.split(' | ')]
        expected = {r['repo']: [r['what'], r['verdict'], r['status']] for r in self.data['repos']}
        self.assertEqual(actual, expected)

    def test_rejected_projects_are_only_in_the_final_folded_section(self):
        output = builder.render(self.data)
        before, rejected = output.split('<a id="not-selected"></a>', 1)
        rejected = rejected.split('<a id="maintenance"></a>', 1)[0]
        self.assertIn('<details>', rejected)
        for row in self.data['repos']:
            entry = f"| [{row['repo']}]"
            if row['tier'] == '看过没选':
                self.assertNotIn(entry, before)
                self.assertIn(entry, rejected)
            else:
                self.assertIn(entry, before)
                self.assertNotIn(entry, rejected)

    def test_reading_priority_controls_folding_without_changing_use_status(self):
        priorities = {r['repo']: r['tier'] for r in self.data['repos']}
        depth = 0
        for line in builder.render(self.data).splitlines():
            if line.startswith('<details>'):
                depth += 1
            elif line == '</details>':
                depth -= 1
            match = re.match(r'^\| \[([^]]+)\]\(https://github.com/', line)
            if match:
                expected_folded = priorities[match[1]] != '精选'
                self.assertEqual(depth > 0, expected_folded, match[1])
        self.assertEqual(depth, 0)

    def test_category_errors_fail_instead_of_silently_hiding_projects(self):
        invalid = deepcopy(self.data)
        invalid['repos'][0]['category'] = '不存在的主类'
        with self.assertRaisesRegex(ValueError, 'invalid category'):
            builder.render(invalid)
        invalid = deepcopy(self.data)
        invalid['repos'][0]['subcategory'] = '不存在的子类'
        with self.assertRaisesRegex(ValueError, 'invalid subcategory'):
            builder.render(invalid)
        invalid = deepcopy(self.data)
        del invalid['repos'][0]['subcategory']
        with self.assertRaisesRegex(ValueError, 'invalid fields'):
            builder.render(invalid)

    def test_navigation_and_single_profile_entry(self):
        output = builder.render(self.data)
        for number in range(1, 13):
            self.assertEqual(output.count(f'id="category-{number}"'), 1)
        anchors = set(re.findall(r'<a id="([^"]+)"></a>', output))
        for target in re.findall(r'\]\(#([^)]+)\)', output):
            self.assertIn(target, anchors)
        own = output.split('## 我自己的项目\n', 1)[1].split('<a id="not-selected">', 1)[0]
        self.assertIn('https://github.com/bmdy6', own)
        self.assertNotRegex(own, r'(?m)^\| ', msg='Do not maintain a second project table')


if __name__ == '__main__':
    unittest.main()
