"""Portable structural validator for candidate knowledge batches (stdlib only)."""
import argparse
import json
import re
import unicodedata
from pathlib import Path

BAD = {'todo', 'tbd', 'nvt', 'n.v.t', 'unknown', 'onbekend', 'missing',
       'ontbreekt', 'nader in te vullen', 'diverse voorbeelden',
       'passende interventie', 'controleer begrip', 'niet van toepassing'}
BAD_REASONS = BAD | {'niet nodig', 'geen reden', 'geen toelichting', 'nvt want nvt'}
DIMENSIONS = {'structure', 'source_fidelity', 'subject_matter', 'didactic_fit',
              'relationship_validity', 'evidence_scope', 'rights', 'portability'}
REF_FIELDS = {'probe_refs', 'signal_refs', 'fix_refs', 'instruction_refs',
              'workform_refs', 'criterion_refs', 'target_refs', 'goal_ref',
              'task_ref', 'parent_action_ref', 'goal_or_action_ref', 'prerequisite_ref',
              'assessment_ref', 'model_ref', 'feedback_refs'}


def normalized_placeholder(x):
    normalized = ' '.join(unicodedata.normalize('NFKC', x).casefold().split())
    return re.sub(r'^[\W_]+|[\W_]+$', '', normalized)


def meaningful(x):
    if isinstance(x, str):
        return bool(x.strip()) and normalized_placeholder(x) not in BAD
    if isinstance(x, (list, dict)):
        return bool(x) and all(meaningful(v) for v in (x.values() if isinstance(x, dict) else x))
    return x is not None and isinstance(x, (int, float, bool))


def meaningful_reason(x):
    return isinstance(x, str) and meaningful(x) and normalized_placeholder(x) not in BAD_REASONS


def check(batch, profiles, families, relations, facets, active, expanded=None):
    errors = []
    counts = {'records': 0, 'required_fields': 0, 'conditional_values': 0,
              'not_applicable': 0, 'relations': 0}
    def err(where, message):
        errors.append(f'{where}: {message}')
    def unique(items, name):
        result = {}
        for x in items:
            key = x.get('id')
            if not isinstance(key, str) or not key.strip() or key in result:
                err(name, 'missing or duplicate ID')
            else:
                result[key] = x
        return result
    pmap = unique(profiles['profiles'], 'profiles')
    children = {c['id']: c for f in families for p in f['parents'] for c in p['children']}
    predicates = unique(relations['relations'], 'predicates')
    facetmap = unique(facets['facets'], 'facets')
    type_map = active['type_profile_map'] if expanded is None else expanded['type_profile_map']
    if expanded is not None:
        pmap = expanded['profiles_by_id']
    for tid, pid in type_map.items():
        if children.get(tid, {}).get('role') != 'record' or pid not in pmap:
            err('registry', f'invalid active mapping {tid}')
    if active['profile_version'] != profiles['version']:
        err('registry', 'active profile map version mismatch')
    expected_versions = ({'taxonomy': active['taxonomy_version'], 'profiles': profiles['version']}
                         if expanded is None else expanded['registry_versions'])
    if batch.get('registry_versions') != expected_versions:
        err('batch', 'registry version mismatch')
    if batch.get('status') != 'candidate':
        err('batch', 'this validator does not admit release-ready records')
    sources = unique(batch.get('sources', []), 'sources')
    records = unique(batch.get('records', []), 'records')
    edges = unique(batch.get('relations', []), 'relations')
    counts['records'], counts['relations'] = len(records), len(edges)
    if not records:
        err('batch', 'empty record collection')
    for sid, s in sources.items():
        for key in ('repository', 'path', 'blob_sha', 'description', 'version', 'rights'):
            if not meaningful(s.get(key)):
                err(sid, f'missing source {key}')
        if not re.fullmatch(r'[0-9a-f]{40}', str(s.get('blob_sha', ''))):
            err(sid, 'invalid source blob SHA')
    for rid, r in records.items():
        for f in profiles['common']['required']:
            if not meaningful(r.get(f['key'])):
                err(rid, f"missing or placeholder common field {f['key']}")
        pid, tid = r.get('profile_id'), r.get('type_id')
        if children.get(tid, {}).get('role') != 'record' or type_map.get(tid) != pid:
            err(rid, 'unmapped or incompatible record type/profile')
        p = pmap.get(pid) if expanded is None else expanded['effective_profiles'].get(tid)
        expected_profile_version = profiles['version'] if expanded is None else (p or {}).get('version')
        if not p or r.get('profile_version') != expected_profile_version:
            err(rid, 'unknown profile or wrong profile version')
            continue
        content = r.get('content')
        if not isinstance(content, dict):
            err(rid, 'content is not an object')
            continue
        expected = {f['key'] for f in p['required'] + p['conditional']}
        if set(content) != expected:
            err(rid, 'content fields differ from profile')
        for field in p['required']:
            key = field['key']
            counts['required_fields'] += 1
            if not meaningful(content.get(key)) or isinstance(content.get(key), dict) and content[key].get('status') in {'missing', 'unknown', 'not_applicable'}:
                err(rid, f'required field {key} is missing, unknown or placeholder')
        for field in p['conditional']:
            key = field['key']
            value = content.get(key)
            if not isinstance(value, dict):
                err(rid, f'conditional field {key} lacks state')
            elif value.get('status') == 'value' and meaningful(value.get('value')):
                counts['conditional_values'] += 1
            elif value.get('status') == 'not_applicable' and meaningful_reason(value.get('reason')):
                if expanded is not None and key in p['required_value_fields']:
                    err(rid, f'conditional field {key} requires a value for this type')
                else:
                    counts['not_applicable'] += 1
            else:
                err(rid, f'conditional field {key} is incomplete or lacks reason')
        reference_fields = REF_FIELDS if expanded is None else REF_FIELDS | {'configuration_ref'}
        for key in expected & reference_fields:
            value = content.get(key)
            if isinstance(value, dict):
                if value.get('status') != 'value':
                    continue
                value = value.get('value')
            vals = value if isinstance(value, list) else [value]
            if any(not isinstance(x, str) or x not in records for x in vals):
                err(rid, f'unresolved local record reference in {key}')
        if expanded is not None:
            if 'source_id' in expected and content.get('source_id') not in sources:
                err(rid, 'unresolved source_id')
            parent_types = {
                'model_ref': {'didactic_model'},
                'task_ref': {'task', 'exit_ticket'},
                'assessment_ref': {'task', 'exit_ticket', 'assessment', 'assessment_instrument'},
                'configuration_ref': {'configuration'},
            }
            for key, allowed in parent_types.items():
                if key not in expected:
                    continue
                value = content.get(key)
                if isinstance(value, dict):
                    if value.get('status') != 'value':
                        continue
                    value = value.get('value')
                vals = value if isinstance(value, list) else [value]
                if any(not isinstance(ref, str) or ref == rid or records.get(ref, {}).get('profile_id') not in allowed for ref in vals):
                    err(rid, f'incompatible or unresolved parent reference in {key}')
        prov = r.get('provenance', {})
        if not isinstance(prov, dict) or not meaningful(prov.get('origin')) or not meaningful(prov.get('derivation')):
            err(rid, 'incomplete provenance')
            prov = {}
        refs = prov.get('source_refs', [])
        if not refs:
            err(rid, 'pilot requires a source reference')
        for s in refs:
            if s.get('source_id') not in sources or not meaningful(s.get('selector')):
                err(rid, 'unresolved source reference')
        q = r.get('quality_status', {})
        if not isinstance(q, dict) or set(q) != DIMENSIONS or any(v != 'not_checked' for v in q.values()):
            err(rid, 'candidate quality status must not self-certify review')
        for f in r.get('classification_refs', []):
            facet = facetmap.get(f.get('facet_id'), {})
            if f.get('value') not in [v['label'] for v in facet.get('values', [])]:
                err(rid, 'unresolved classification')
        expected_edges = {eid for eid, e in edges.items() if rid in (e.get('subject_id'), e.get('object_id'))}
        if sorted(r.get('relation_refs', [])) != sorted(expected_edges):
            err(rid, 'missing, duplicate or incorrect relation back-reference')
    for eid, e in edges.items():
        if e.get('subject_id') not in records or e.get('object_id') not in records or e.get('subject_id') == e.get('object_id'):
            err(eid, 'unresolved or self-referencing relation endpoint')
        pred = predicates.get(e.get('predicate'))
        if not pred:
            err(eid, 'unknown predicate')
        elif pred.get('context_or_conditions_required') and not meaningful(e.get('conditions')):
            err(eid, 'missing required relation conditions')
        rules = active.get('pilot_relation_profiles', {}).get(e.get('predicate')) if expanded is None else None
        if rules:
            pair = [records.get(e.get('subject_id'), {}).get('profile_id'), records.get(e.get('object_id'), {}).get('profile_id')]
            if pair not in rules:
                err(eid, 'incompatible endpoint profiles for pilot relation')
        for key in ('rationale', 'context', 'provenance'):
            if not meaningful(e.get(key)):
                err(eid, f'missing relation {key}')
        if e.get('review_status') != 'not_checked':
            err(eid, 'candidate relation must not self-certify review')
    return {'ok': not errors, 'counts': counts, 'errors': errors,
            'scope': 'structural_candidate_check_only', 'release_admission': False}


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('batch', type=Path)
    ap.add_argument('--register', type=Path, default=Path(__file__).resolve().parents[2] / 'register')
    ap.add_argument('--extended', action='store_true', help='Use all versioned candidate contracts; no release admission')
    args = ap.parse_args()
    def load(name):
        return json.loads((args.register / name).read_text(encoding='utf-8'))
    try:
        expanded = None
        if args.extended:
            from contract_registry import load_extended
            expanded = load_extended(args.register)
        report = check(json.loads(args.batch.read_text(encoding='utf-8')), load('quality-profiles.json'),
                       load('families-01-07.json')['families'] + load('families-08-14.json')['families'],
                       load('relations.json'), load('classifications-and-indexes.json'), load('active-type-profiles.json'), expanded=expanded)
    except (KeyError, TypeError, ValueError, AttributeError, OSError) as e:
        report = {'ok': False, 'errors': [f'Malformed input: {e}'], 'scope': 'structural_candidate_check_only', 'release_admission': False}
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0 if report['ok'] else 1


if __name__ == '__main__':
    raise SystemExit(main())
