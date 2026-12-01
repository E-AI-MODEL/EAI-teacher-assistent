"""Check the exact pilot artefacts, public reading routes and SVG record links.

These tests verify provenance and structural integrity, not teaching effectiveness.
"""
from collections import Counter
import hashlib
import json
from pathlib import Path
import re
import unittest
from urllib.parse import unquote
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[2]
REPO = ROOT.parent
PILOT = ROOT / 'candidates' / 'production-pilot-002'


def load(path):
    return json.loads(path.read_text(encoding='utf-8'))


def blob_sha(path):
    data = path.read_bytes()
    return hashlib.sha1(f'blob {len(data)}\0'.encode() + data).hexdigest()


def pointer(doc, value):
    if not value.startswith('/'):
        raise ValueError(f'Expected a JSON pointer: {value}')
    for part in value.split('/')[1:]:
        key = part.replace('~1', '/').replace('~0', '~')
        doc = doc[int(key)] if isinstance(doc, list) else doc[key]
    return doc


class ProductionPilotTests(unittest.TestCase):
    def test_exact_pilot_and_source_snapshots(self):
        for topic in ('wi', 'nl'):
            with self.subTest(topic=topic):
                path = PILOT / f'{topic}.json'
                batch = load(path)
                manifest = load(PILOT / f'{topic}.manifest.json')
                self.assertEqual(blob_sha(path), manifest['quality_results']['record_blob_sha'])
                self.assertEqual(batch['batch_id'], manifest['batch_id'])
                self.assertEqual(batch['registry_versions'], manifest['profile_versions'])
                self.assertEqual(len(batch['records']), manifest['coverage_delta']['candidate_records'])
                self.assertEqual(len(batch['relations']), manifest['coverage_delta']['relations'])
                self.assertEqual([r['id'] for r in batch['records']], manifest['created_record_ids'])
                self.assertEqual(len(set(manifest['created_record_ids'])), len(batch['records']))
                self.assertEqual(dict(Counter(r['type_id'][:3] for r in batch['records'])),
                                 manifest['scope_and_work_inventory']['families'])
                self.assertEqual(set(manifest['scope_and_work_inventory']['families']),
                                 {f'F{i:02}' for i in range(1, 15)})
                self.assertEqual(manifest['coverage_delta']['admitted_records'], 0)
                self.assertFalse(manifest['quality_results']['release_admission'])
                self.assertEqual(manifest['quality_results']['actual_performance_records'], 0)
                self.assertEqual(manifest['coverage_delta']['complete_curriculum_goals'], 0)
                for name in manifest['expected_deliverables']:
                    self.assertTrue((PILOT / name).is_file(), name)
                docs = {}
                for source in batch['sources']:
                    source_path = REPO / source['path']
                    self.assertEqual(blob_sha(source_path), source['blob_sha'])
                    docs[source['id']] = load(source_path)
                self.assertEqual(
                    {(s['id'], s['path'], s['blob_sha']) for s in batch['sources']},
                    {(s['id'], s['path'], s['blob_sha']) for s in manifest['source_snapshot_ids']})
                for rec in batch['records']:
                    for ref in rec['provenance']['source_refs']:
                        self.assertIsNotNone(pointer(docs[ref['source_id']], ref['selector']))
                    if rec['type_id'].startswith('F01.'):
                        ref, = rec['provenance']['source_refs']
                        original = pointer(docs[ref['source_id']], ref['selector'])
                        self.assertEqual(original['original_statement'], rec['content']['original_statement'])
                    self.assertTrue(all(v == 'not_checked' for v in rec['quality_status'].values()))
                self.assertFalse(any(e['predicate'] == 'demonstrates' for e in batch['relations']))

    def test_record_and_relation_diagram(self):
        batch = load(PILOT / 'wi.json')
        svg = ET.parse(REPO / 'docs/illustraties/kennisrelaties.svg').getroot()
        ids = {x.attrib['data-record-id'] for x in svg.iter() if 'data-record-id' in x.attrib}
        self.assertEqual(len(ids), 6)
        self.assertLessEqual(ids, {r['id'] for r in batch['records']})
        drawn = {(x.attrib['data-subject'], x.attrib['data-predicate'], x.attrib['data-object'])
                 for x in svg.iter() if 'data-subject' in x.attrib}
        self.assertEqual(len(drawn), 5)
        self.assertLessEqual(drawn, {(e['subject_id'], e['predicate'], e['object_id'])
                                     for e in batch['relations']})
        self.assertEqual(ids, {node for s, p, o in drawn for node in (s, o)})
        overview = ET.parse(REPO / 'docs/illustraties/project-overzicht.svg').getroot()
        overview_text = ' '.join(overview.itertext())
        general = load(ROOT / 'candidates/pilot-general-001.json')
        first = ROOT / 'candidates' / 'production-001'
        total = (sum(len(load(PILOT / f'{t}.json')['records']) for t in ('wi', 'nl'))
                 + sum(len(load(first / f'production-001-{t}.json')['records']) for t in ('wi', 'nl'))
                 + len(general['records']))
        self.assertIn(f'{total} kandidaat-records', overview_text)

    def test_public_reading_routes(self):
        documents = [
            'README.md', 'docs/TECHNICAL-RESEARCH.md', 'knowledge/README.md',
            'knowledge/framework/README.md', 'knowledge/framework/USAGE.md',
            'knowledge/framework/VALIDATION.md', 'knowledge/engineering/README.md',
            'knowledge/candidates/README.md', 'knowledge/candidates/COMPARISON.md',
            'knowledge/candidates/production-001/README.md', 'docs/illustraties/PROJECTDIAGRAMMEN.md',
            'knowledge/candidates/production-pilot-002/README.md',
            'knowledge/candidates/production-pilot-002/REVIEW.md',
            'knowledge/curriculum/README.md', 'knowledge/data/README.md',
            'docs/illustraties/atlas/README.md',
        ]
        for rel in documents:
            doc = REPO / rel
            for match in re.finditer(r'\]\(([^)]+)\)', doc.read_text(encoding='utf-8')):
                target = match.group(1).split('#', 1)[0]
                if not target or '://' in target or target.startswith('mailto:'):
                    continue
                dest = (doc.parent / unquote(target)).resolve()
                with self.subTest(document=rel, target=target):
                    self.assertTrue(dest.is_relative_to(REPO), target)
                    self.assertTrue(dest.exists(), target)


if __name__ == '__main__':
    unittest.main()
