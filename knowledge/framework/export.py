"""Create and verify a definition-only candidate export from the canonical register.

No network, package install, application, or knowledge records are required.
Checks structure and file integrity, not authorship, rights or didactic validity.
"""
import argparse
import hashlib
import json
from pathlib import Path
import runpy
import shutil

CANONICAL = {
    'VISION.md',
    'register/MASTER.md',
    'register/families-01-07.json', 'register/families-08-14.json',
    'register/classifications-and-indexes.json', 'register/relations.json',
    'register/record-contracts.json', 'register/record-contracts-addendum.json',
    'register/quality-profiles.json', 'register/supplementary-quality-profiles.json',
    'register/type-profile-candidates.json', 'register/record-type-profile-status.json',
    'register/active-type-profiles.json', 'register/fill-protocol.json',
    'register/contract-decisions.json', 'register/supplementary-contract-review.json',
    'engineering/validation/contract_registry.py', 'engineering/validation/validate.py',
}
FRAMEWORK = {
    'framework/README.md', 'framework/USAGE.md', 'framework/VALIDATION.md',
    'framework/manifest.json', 'framework/export.py',
}
INTEGRITY = 'export-integrity.json'


def require(condition, message):
    if not condition:
        raise ValueError(message)


def git_blob(data):
    return hashlib.sha1(f'blob {len(data)}\0'.encode() + data).hexdigest()


def read(root, rel):
    path = root / rel
    require(path.is_file() and not path.is_symlink()
            and path.resolve().is_relative_to(root.resolve()),
            f'missing or unsafe file: {rel}')
    return path.read_bytes()


def load(root, rel):
    return json.loads(read(root, rel))


def check(root):
    root = Path(root).resolve()
    manifest = load(root, 'framework/manifest.json')
    entries = manifest['canonical_files']
    lock = {e['path']: e['blob_sha'] for e in entries}
    require(len(entries) == len(lock) and set(lock) == CANONICAL,
            'canonical manifest allowlist mismatch')
    require(len(manifest['framework_files']) == len(FRAMEWORK)
            and set(manifest['framework_files']) == FRAMEWORK,
            'framework manifest allowlist mismatch')
    require(manifest['status'] == 'design_candidate_not_released'
            and manifest['validation']['release_admission'] is False,
            'unexpected release status')
    for rel, expected in lock.items():
        require(git_blob(read(root, rel)) == expected, f'blob mismatch: {rel}')
    for rel in FRAMEWORK:
        read(root, rel)
    families = []
    for rel in ('families-01-07.json', 'families-08-14.json'):
        doc = load(root, 'register/' + rel)
        require(doc['version'] == manifest['taxonomy_version'], 'taxonomy version mismatch')
        families.extend(doc['families'])
    parents = [p for f in families for p in f['parents']]
    children = [c for p in parents for c in p['children']]
    require(len({x['id'] for x in families + parents + children}) ==
            len(families) + len(parents) + len(children), 'duplicate taxonomy ID')
    roles = {role: sum(c['role'] == role for c in children)
             for role in ('record', 'facet', 'relation', 'field')}
    counts = {'families': len(families), 'parents': len(parents),
              'children': len(children), 'record_categories': roles['record'],
              'facet_categories': roles['facet'], 'relation_categories': roles['relation'],
              'field_categories': roles['field'],
              'relation_types': len(load(root, 'register/relations.json')['relations']),
              'index_dimensions': len(load(root, 'register/classifications-and-indexes.json')['facets'])}
    require(sum(roles.values()) == len(children), 'unknown taxonomy role')
    resolver = runpy.run_path(str(root / 'engineering/validation/contract_registry.py'))
    resolved = resolver['load_extended'](root / 'register')
    for key in ('original_contract_groups', 'additional_contract_definitions',
                'contract_definitions_total'):
        counts[key] = resolved['counts'][key]
    require(counts == manifest['counts'], 'manifest counts mismatch')
    require(resolved['registry_versions'] == manifest['registry_versions'],
            'registry version mismatch')
    require(resolved['release_admission'] is False, 'unexpected release admission')
    return {'version': manifest['version'], 'counts': counts,
            'locked_files': len(lock), 'scope': 'structural_integrity_only',
            'release_admission': False}


def export(root, output):
    root, output = Path(root).resolve(), Path(output).resolve()
    require(not output.exists(), 'export destination already exists')
    require(not output.is_relative_to(root), 'export destination must be outside source root')
    check(root)
    files = {rel: read(root, rel) for rel in sorted(CANONICAL | FRAMEWORK)}
    output.mkdir(parents=True, exist_ok=False)
    try:
        for rel, data in files.items():
            dest = output / rel
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(data)
        integrity = {'algorithm': 'sha256',
                     'files': {rel: hashlib.sha256(data).hexdigest()
                               for rel, data in files.items()}}
        (output / INTEGRITY).write_text(json.dumps(integrity, indent=2, sort_keys=True) + '\n',
                                       encoding='utf-8')
        return verify_export(output)
    except Exception:
        shutil.rmtree(output)
        raise


def verify_export(root):
    root = Path(root).resolve()
    expected = CANONICAL | FRAMEWORK | {INTEGRITY}
    actual = {p.relative_to(root).as_posix() for p in root.rglob('*') if p.is_file() or p.is_symlink()}
    require(actual == expected, 'export file set mismatch')
    integrity = load(root, INTEGRITY)
    require(integrity['algorithm'] == 'sha256'
            and set(integrity['files']) == expected - {INTEGRITY},
            'integrity manifest file set mismatch')
    for rel, digest in integrity['files'].items():
        require(hashlib.sha256(read(root, rel)).hexdigest() == digest,
                f'export SHA-256 mismatch: {rel}')
    report = check(root)
    return {**report, 'exported_files': len(expected), 'standalone_structure_verified': True}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[1])
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--check', action='store_true')
    mode.add_argument('--output', type=Path)
    mode.add_argument('--verify-export', action='store_true')
    args = parser.parse_args()
    try:
        result = (export(args.root, args.output) if args.output is not None
                  else verify_export(args.root) if args.verify_export
                  else check(args.root))
        print(json.dumps({'ok': True, **result}, indent=2, ensure_ascii=False))
        return 0
    except (ValueError, KeyError, TypeError, OSError, AttributeError) as exc:
        print(json.dumps({'ok': False, 'error': str(exc), 'release_admission': False}))
        return 1


if __name__ == '__main__':
    raise SystemExit(main())
