"""The public catalog must reject private or unclassified input rows."""
import copy
import json
from pathlib import Path
import unittest

from build_project_catalog import render


class PublicCatalogTests(unittest.TestCase):
    def setUp(self):
        path = Path(__file__).resolve().parents[1] / 'data/public-projects.json'
        self.data = json.loads(path.read_text(encoding='utf-8'))

    def test_snapshot_includes_both_public_owners_and_every_row(self):
        self.assertGreater(len(self.data['projects']), 0)
        output = render(self.data)
        for row in self.data['projects']:
            self.assertEqual(row['visibility'], 'public')
            self.assertIn('[' + row['repository'] + ']', output)
        self.assertEqual({row['repository'].split('/')[0] for row in self.data['projects']}, {'sargonxg', 'TACITUS-me'})

    def test_generated_map_is_current(self):
        generated = Path(__file__).resolve().parents[1] / 'docs/PUBLIC_PROJECT_MAP.md'
        self.assertEqual(generated.read_text(encoding='utf-8'), render(self.data))

    def test_private_and_unclassified_rows_are_rejected(self):
        for visibility in ['private', 'internal', None]:
            data = copy.deepcopy(self.data)
            data['projects'][0]['visibility'] = visibility
            with self.assertRaises(ValueError):
                render(data)

    def test_duplicates_bad_owner_and_wrong_source_url_are_rejected(self):
        for mutation in ['duplicate', 'owner', 'url']:
            data = copy.deepcopy(self.data)
            if mutation == 'duplicate':
                data['projects'].append(data['projects'][0])
            if mutation == 'owner':
                data['projects'][0]['repository'] = 'unknown/example'
                data['projects'][0]['source_url'] = 'https://github.com/unknown/example'
            if mutation == 'url':
                data['projects'][0]['source_url'] = 'https://example.invalid'
            with self.assertRaises(ValueError):
                render(data)

    def test_selection_cap_and_profile(self):
        for mutation in ('extra', 'profile', 'case'):
            data = copy.deepcopy(self.data)
            rows = data['projects']
            if mutation == 'extra':
                extra = dict(rows[0], repository='sargonxg/extra', source_url='https://github.com/sargonxg/extra')
                extra['group'] = 'maintained'
                rows.append(extra)
            elif mutation == 'profile':
                next(r for r in rows if r['repository'] == 'TACITUS-me/.github')['group'] = 'other'
            else:
                name = 'sargonxg/' + rows[0]['repository'].split('/')[1].swapcase()
                rows.append(dict(rows[0], repository=name, source_url='https://github.com/'+name, group='other'))
            with self.subTest(change=mutation), self.assertRaises(ValueError):
                render(data)

    def test_unknown_group_is_rejected(self):
        data = copy.deepcopy(self.data)
        data['projects'][0]['group'] = 'unclassified'
        with self.assertRaises(ValueError):
            render(data)


if __name__ == '__main__':
    unittest.main()
