"""Standalone framework export tests, included in existing knowledge CI."""
import importlib.util
import json
from pathlib import Path
import shutil
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[2]
SPEC = importlib.util.spec_from_file_location('framework_export', ROOT / 'framework/export.py')
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class FrameworkExportTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.dest = Path(self.temp.name) / 'standalone'

    def test_locked_master_and_contracts(self):
        report = MODULE.check(ROOT)
        self.assertEqual(report['counts']['record_categories'], 337)
        self.assertEqual(report['counts']['contract_definitions_total'], 52)
        self.assertEqual(report['counts']['families'], 14)
        self.assertFalse(report['release_admission'])

    def test_export_and_isolated_resolver(self):
        result = MODULE.export(ROOT, self.dest)
        self.assertTrue(result['standalone_structure_verified'])
        self.assertFalse(result['release_admission'])
        self.assertEqual(result['exported_files'], 24)
        for directory in ('curriculum', 'data', 'candidates', 'source-expansion-002'):
            self.assertFalse((self.dest / directory).exists())
        self.assertEqual(result, MODULE.verify_export(self.dest))
        for rel in MODULE.CANONICAL:
            self.assertEqual((self.dest / rel).read_bytes(), (ROOT / rel).read_bytes())

    def test_existing_destination_rejected_without_overwrite(self):
        self.dest.mkdir()
        sentinel = self.dest / 'keep.txt'
        sentinel.write_text('keep', encoding='utf-8')
        with self.assertRaisesRegex(ValueError, 'already exists'):
            MODULE.export(ROOT, self.dest)
        self.assertEqual(sentinel.read_text(encoding='utf-8'), 'keep')

    def test_extra_file_rejected(self):
        MODULE.export(ROOT, self.dest)
        (self.dest / 'extra.json').write_text('{}', encoding='utf-8')
        with self.assertRaisesRegex(ValueError, 'file set mismatch'):
            MODULE.verify_export(self.dest)

    def test_missing_file_rejected(self):
        MODULE.export(ROOT, self.dest)
        (self.dest / 'register/relations.json').unlink()
        with self.assertRaisesRegex(ValueError, 'file set mismatch'):
            MODULE.verify_export(self.dest)

    def test_changed_master_rejected_even_with_rewritten_integrity(self):
        MODULE.export(ROOT, self.dest)
        path = self.dest / 'register/MASTER.md'
        path.write_bytes(path.read_bytes() + b'\nmodified\n')
        integrity_path = self.dest / MODULE.INTEGRITY
        integrity = json.loads(integrity_path.read_text(encoding='utf-8'))
        integrity['files']['register/MASTER.md'] = MODULE.hashlib.sha256(path.read_bytes()).hexdigest()
        integrity_path.write_text(json.dumps(integrity), encoding='utf-8')
        with self.assertRaisesRegex(ValueError, 'blob mismatch'):
            MODULE.verify_export(self.dest)

    def test_changed_framework_doc_rejected(self):
        MODULE.export(ROOT, self.dest)
        path = self.dest / 'framework/USAGE.md'
        path.write_bytes(path.read_bytes() + b'\nmodified\n')
        with self.assertRaisesRegex(ValueError, 'SHA-256 mismatch'):
            MODULE.verify_export(self.dest)

    def test_allowlist_cannot_add_dataset_via_manifest(self):
        MODULE.export(ROOT, self.dest)
        path = self.dest / 'framework/manifest.json'
        manifest = json.loads(path.read_text(encoding='utf-8'))
        manifest['canonical_files'].append({'path': 'candidates/pilot-general-001.json',
                                           'blob_sha': '0' * 40})
        path.write_text(json.dumps(manifest), encoding='utf-8')
        with self.assertRaisesRegex(ValueError, 'allowlist mismatch'):
            MODULE.check(self.dest)


if __name__ == '__main__':
    unittest.main()
