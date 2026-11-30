"""Resolve the fixed taxonomy to the original and additional candidate contracts."""
import argparse
import hashlib
import json
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


def unique(items, key):
    out = {}
    for item in items:
        identity = item[key]
        require(isinstance(identity, str) and identity and identity not in out,
                f'duplicate or invalid {key}: {identity}')
        out[identity] = item
    return out


def resolve(original, quality, supplementary, addendum, mapping, status, active, families):
    types = unique([c for f in families for p in f['parents']
                    for c in p['children'] if c['role'] == 'record'], 'id')
    base = unique(original['contracts'], 'id')
    extra = unique(addendum['contracts'], 'id')
    old_profiles = unique(quality['profiles'], 'id')
    new_profiles = unique(supplementary['profiles'], 'id')
    require(not (base.keys() & extra.keys()), 'contract ID collision')
    require(base.keys() == old_profiles.keys() and extra.keys() == new_profiles.keys(),
            'contract/profile set mismatch')
    profiles = {**old_profiles, **new_profiles}
    rows = unique(mapping['mappings'], 'type_id')
    statuses = unique(status['records'], 'type_id')
    require(types.keys() == rows.keys() == statuses.keys(), 'record category coverage mismatch')
    require(mapping['taxonomy_version'] == active['taxonomy_version'] == addendum['taxonomy_version'],
            'taxonomy version mismatch')
    require(mapping['base_quality_profile_version'] == quality['version']
            and mapping['supplementary_profile_version'] == supplementary['version'],
            'profile registry version mismatch')
    require(mapping['contract_addendum_ref'] == 'record-contracts-addendum.json',
            'missing contract addendum reference')
    require(addendum['profile_ref'] == 'supplementary-quality-profiles.json',
            'wrong addendum profile reference')
    effective = {}
    for tid, row in rows.items():
        pid = row['profile_id']
        require(pid in profiles and row['contract_group'] == pid, f'invalid contract mapping {tid}')
        profile = profiles[pid]
        require(row['profile_version'] == profile['version'], f'profile version mismatch {tid}')
        require(row['contract_ref'] == ('record-contracts-addendum.json' if pid in extra else 'record-contracts.json'),
                f'wrong contract reference {tid}')
        require(bool(row['type_acceptance'].strip()) and bool(row['reject_if'].strip()),
                f'missing substantive type boundary {tid}')
        req = profile['required'] + row['additional_required']
        cond = profile['conditional'] + row['additional_conditional']
        fields = unique(req + cond, 'key')
        require(all(isinstance(f['definition'], str) and f['definition'].strip() for f in fields.values()),
                f'missing field definition {tid}')
        must = unique(row['required_conditional_values'], 'key')
        require(set(must) <= {f['key'] for f in cond} and all(
            f['required_state'] == 'value' and f['reason'].strip() for f in must.values()),
            f'invalid conditional requirement {tid}')
        require(statuses[tid]['candidate_contract_group'] == pid
                and statuses[tid]['candidate_profile_id'] == pid
                and statuses[tid]['contract_ref'] == row['contract_ref'],
                f'status mapping mismatch {tid}')
        require(not row['production_admitted'] and not statuses[tid]['production_admitted'],
                f'candidate cannot self-admit {tid}')
        if pid in extra:
            require(profile['contract_id'] == pid and extra[pid]['profile_version'] == profile['version']
                    and row['contract_fit_disposition'] == 'defined_additional_contract',
                    f'undefined additional contract {tid}')
        effective[tid] = {**profile, 'required': req, 'conditional': cond,
                          'required_value_fields': sorted(must)}
    for pid, contract in extra.items():
        expected = {tid for tid, row in rows.items() if row['profile_id'] == pid}
        require(len(contract['record_type_ids']) == len(expected)
                and set(contract['record_type_ids']) == expected and expected,
                f'additional contract type set mismatch {pid}')
    for tid, pid in active['type_profile_map'].items():
        require(rows[tid]['profile_id'] == pid and statuses[tid]['profile_id'] == pid,
                f'pilot mapping changed {tid}')
    require(all(st['profile_id'] == active['type_profile_map'].get(tid) for tid, st in statuses.items()),
            'unexpected active profile')
    counts = {'record_categories': len(types), 'original_contract_groups': len(base),
              'additional_contract_definitions': len(extra),
              'contract_definitions_total': len(profiles),
              'additional_contract_record_categories': sum(r['profile_id'] in extra for r in rows.values()),
              'unmapped_contract_categories': 0}
    require(all(addendum['counts'][k] == v for k, v in counts.items()), 'addendum count mismatch')
    require(status['counts']['contract_defined'] == len(types)
            and status['counts']['contract_gap_candidates'] == 0,
            'outdated contract status counts')
    return {'profiles_by_id': profiles, 'effective_profiles': effective,
            'type_profile_map': {t: r['profile_id'] for t, r in rows.items()},
            'registry_versions': {'taxonomy': mapping['taxonomy_version'],
                                  'profiles': quality['version'],
                                  'contract_addendum': addendum['version'],
                                  'type_mapping': mapping['version'],
                                  'supplementary_profiles': supplementary['version']},
            'counts': counts, 'release_admission': False}


def load_extended(register):
    register = Path(register)
    def load(name):
        return json.loads((register / name).read_text(encoding='utf-8'))
    addendum = load('record-contracts-addendum.json')
    raw = (register / 'record-contracts.json').read_bytes()
    blob = hashlib.sha1(f'blob {len(raw)}\0'.encode() + raw).hexdigest()
    require(blob == addendum['base_contract_blob'], 'original contract blob changed')
    return resolve(json.loads(raw), load('quality-profiles.json'),
                   load('supplementary-quality-profiles.json'), addendum,
                   load('type-profile-candidates.json'), load('record-type-profile-status.json'),
                   load('active-type-profiles.json'),
                   load('families-01-07.json')['families'] + load('families-08-14.json')['families'])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--register', type=Path, default=Path(__file__).resolve().parents[2] / 'register')
    args = parser.parse_args()
    try:
        resolved = load_extended(args.register)
        print(json.dumps({'ok': True, 'counts': resolved['counts'],
                          'registry_versions': resolved['registry_versions'],
                          'release_admission': False}, ensure_ascii=False, indent=2))
        return 0
    except (ValueError, KeyError, TypeError, OSError, AttributeError) as e:
        print(json.dumps({'ok': False, 'error': str(e), 'release_admission': False}))
        return 1


if __name__ == '__main__':
    raise SystemExit(main())
