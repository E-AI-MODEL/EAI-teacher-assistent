"""Check both actual authored candidate bundles; no release or semantic certification."""
import copy
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[2]
REPO = ROOT.parent
BUNDLES = ROOT / 'candidates' / 'production-001'
VALIDATOR = ROOT / 'engineering' / 'validation' / 'validate.py'


def load(path):
    return json.loads(path.read_text(encoding='utf-8'))


def blob_sha(path):
    raw = path.read_bytes()
    return hashlib.sha1(f'blob {len(raw)}\0'.encode() + raw).hexdigest()


def pointer(doc, selector):
    if not selector.startswith('/'):
        raise ValueError(f'not a JSON pointer: {selector}')
    for part in selector[1:].split('/'):
        key = part.replace('~1', '/').replace('~0', '~')
        doc = doc[int(key)] if isinstance(doc, list) else doc[key]
    return doc


def validate(path):
    run = subprocess.run([sys.executable, str(VALIDATOR), str(path), '--extended'],
                         capture_output=True, text=True, check=False)
    return run.returncode, json.loads(run.stdout)


class Production001Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.pairs = []
        for subject in ('wi', 'nl'):
            path = BUNDLES / f'production-001-{subject}.json'
            cls.pairs.append((path, load(path),
                              load(BUNDLES / f'production-001-{subject}.manifest.json')))
        cls.protocol = load(ROOT / 'register' / 'fill-protocol.json')

    def test_real_candidate_batches(self):
        for path, batch, _ in self.pairs:
            with self.subTest(path=path.name):
                code, report = validate(path)
                self.assertEqual(code, 0, report)
                self.assertTrue(report['ok'], report)
                self.assertFalse(report['release_admission'])
                self.assertEqual(report['counts']['records'], len(batch['records']))
                self.assertEqual(report['counts']['relations'], len(batch['relations']))

    def test_manifests_match_actual_bundles(self):
        global_records, global_relations = set(), set()
        for path, batch, manifest in self.pairs:
            with self.subTest(path=path.name):
                self.assertFalse(set(self.protocol['batch_manifest_required']) - set(manifest))
                self.assertEqual(manifest['batch_id'], batch['batch_id'])
                ids = {r['id'] for r in batch['records']}
                relations = {r['id'] for r in batch['relations']}
                self.assertEqual(len(ids), len(batch['records']))
                self.assertEqual(len(relations), len(batch['relations']))
                self.assertFalse(ids & global_records)
                self.assertFalse(relations & global_relations)
                global_records.update(ids)
                global_relations.update(relations)
                self.assertCountEqual(manifest['created_record_ids'], ids)
                self.assertEqual(manifest['profile_versions'], batch['registry_versions'])
                self.assertEqual(manifest['coverage_delta']['new_candidate_records'], len(ids))
                self.assertEqual(manifest['coverage_delta']['new_candidate_relations'], len(relations))
                self.assertEqual(manifest['coverage_delta']['admitted_records'], 0)
                self.assertFalse(manifest['coverage_delta']['full_goal_coverage'])
                expected = {r['id']: (r['type_id'], r['profile_id'], r['profile_version'], set(r['content']))
                            for r in batch['records']}
                actual = {r['record_id']: (r['type_id'], r['profile_id'], r['profile_version'], set(r['fields']))
                          for r in manifest['applicable_fields']}
                self.assertEqual(expected, actual)
                inventory = manifest['scope_and_work_inventory']['family_inventory']
                self.assertCountEqual([row['family'] for row in inventory],
                                      [f'F{i:02}' for i in range(1, 15)])
                for row in inventory:
                    self.assertCountEqual(row['record_ids'], [r['id'] for r in batch['records']
                        if r['type_id'].startswith(row['family'] + '.')])
                    self.assertTrue(row['remaining'])
                for rel in manifest['expected_deliverables']:
                    self.assertTrue((BUNDLES / rel).is_file(), rel)

    def test_sources_and_exact_goal_statements(self):
        for path, batch, manifest in self.pairs:
            with self.subTest(path=path.name):
                docs = {}
                sources = {s['id']: s for s in batch['sources']}
                for sid, source in sources.items():
                    p = REPO / source['path']
                    self.assertEqual(blob_sha(p), source['blob_sha'])
                    docs[sid] = load(p)
                self.assertEqual({s['id']: (s['path'], s['blob_sha']) for s in batch['sources']},
                                 {s['id']: (s['path'], s['blob_sha']) for s in manifest['source_snapshot_ids']})
                for record in batch['records']:
                    for ref in record['provenance']['source_refs']:
                        self.assertIsNotNone(pointer(docs[ref['source_id']], ref['selector']))
                for ref in manifest['scope_and_work_inventory']['source_inventory']:
                    self.assertIsNotNone(pointer(docs[ref['source_id']], ref['selector']))
                for entry in manifest['curriculum_source_versions']:
                    original = pointer(docs[entry['source_id']], entry['selector'])
                    self.assertEqual(original['id'], entry['id'])
                    found = [r for r in batch['records'] if r['type_id'].startswith('F01.')
                             and r['content']['source_goal_ref'] == original['id']]
                    self.assertEqual(len(found), 1)
                    self.assertEqual(found[0]['content']['original_statement'],
                                     original['original_statement'])
                for key in ('active_type_profile_map', 'generation_or_extraction_method_version',
                            'reference_set_version'):
                    entry = manifest[key]
                    self.assertEqual(blob_sha(REPO / entry['path']), entry['blob_sha'])

    def test_author_does_not_promote_candidates(self):
        for _, batch, manifest in self.pairs:
            self.assertEqual(batch['status'], 'candidate')
            self.assertTrue(all(set(r['quality_status'].values()) == {'not_checked'}
                                for r in batch['records']))
            self.assertTrue(all(r['review_status'] == 'not_checked' for r in batch['relations']))
            self.assertNotIn('demonstrates', {r['predicate'] for r in batch['relations']})
            self.assertTrue(all(v != 'admitted' for v in manifest['quality_results']['gates'].values()))

    def test_reject_broken_required_field_and_local_reference(self):
        _, batch, _ = self.pairs[0]
        for mutation in ('required', 'reference', 'edge'):
            with self.subTest(mutation=mutation), tempfile.TemporaryDirectory() as temp:
                altered = copy.deepcopy(batch)
                if mutation == 'required':
                    del altered['records'][0]['content']['original_statement']
                elif mutation == 'reference':
                    task = next(r for r in altered['records'] if r['id'] == 'WI-APPLY')
                    task['content']['target_refs'] = ['NONEXISTENT']
                else:
                    record = next(r for r in altered['records'] if r['relation_refs'])
                    record['relation_refs'].pop()
                p = Path(temp) / 'invalid.json'
                p.write_text(json.dumps(altered), encoding='utf-8')
                code, report = validate(p)
                self.assertNotEqual(code, 0, report)
                self.assertFalse(report['ok'], report)


if __name__ == '__main__':
    unittest.main()
