"""Replay frozen 4a.6 cases through the opt-in candidate, not a shadow runtime."""
import argparse
from copy import deepcopy
from hashlib import sha1, sha256
import importlib.util
import json
from pathlib import Path
import sys
from datetime import datetime, timezone

ROOT = Path(__file__).resolve().parent
FROZEN = {
    'inputs.json': '104dca64db184c473b74519374042d091c4c90d9',
    'expected.json': '0b7f475761f7f9801b1dbae55033ec9a7dc02cee',
    'PROTOCOL.md': 'e1cde30e752601ee84a194872d0bb5dfd4df8951',
    '../fixture.json': 'd4993a49a6c4c66212fe58f97f34a1752ad9a8ee',
    '../runtime.py': '1dec025dceb02c8af9e6c327935cb7f76726e199',
}


def blob(data):
    return sha1(f'blob {len(data)}\0'.encode() + data).hexdigest()


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(',', ':'), allow_nan=False).encode()


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def load():
    files = {name: (ROOT / name).read_bytes() for name in FROZEN}
    for name, data in files.items():
        require(blob(data) == FROZEN[name], f'Frozen file changed: {name}')
    inp, exp, fixture = (json.loads(files[n]) for n in ('inputs.json', 'expected.json', '../fixture.json'))
    require(inp['schema'] == exp['schema'] == 'neutral-4a6-v1', 'schema mismatch')
    ids = [c['id'] for c in inp['cases']]
    require(ids == [c['id'] for c in exp['cases']] and len(ids) == len(set(ids)), 'case IDs')
    require(len(ids) == 22, 'case count')
    count = 0
    for case, target in zip(inp['cases'], exp['cases']):
        requests = sum('request' in action for action in case['actions'])
        require(requests == len(target['rows']), f'{case["id"]}: row count')
        count += requests
        for row in target['rows']:
            require(row['stub_calls'] == int(row['context'] is not None), 'stub/context mismatch')
            require(row['outcome']['status'] == 'OK' or 'payload' not in row['outcome'], 'error payload')
            require(row['per_turn']['reuse'] == 0 and row['per_turn']['reviews'] ==
                    row['relevant_change']['reviews'] + row['relevant_change']['reuse'], 'review counters')
    require(count == 92, 'request count')
    return inp, exp, fixture


def apply_event(rt, event):
    if isinstance(event, str):
        rt.event(event)
    else:
        rt.observe(**event)


def run_case(Runtime, fixture, defaults, comparator, case, target, record):
    factors = {k: defaults[k] for k in 'PRM'} | case.get('factors', {})
    bits = ''.join(str(comparator['S'] if k == 'S' else factors[k]) for k in 'PSRM')
    arm = case.get('arm', defaults['arm'])
    config = {'arm': arm, 'factors': bits, 'strategy_mode': comparator['name'],
              'strategy_window': defaults['window']}
    rt = Runtime(deepcopy(fixture), config)
    record.update(config=config, rows=[], traces=rt.traces, attempts=rt.attempts)
    initial_revision = rt.revision
    rt.observe(**defaults['initial'])
    require(rt.revision == initial_revision, 'initial identical observation changed revision')
    for action in case['actions']:
        if 'event' in action:
            apply_event(rt, action['event'])
            continue
        if 'observe' in action:
            apply_event(rt, action['observe'])
            continue
        step = defaults['request'] | action['request']
        actor = step['actor']
        request = {k: step[k] for k in ('id', 'session', 'op', 'arg')}
        request.update(scope=step.get('scope', actor), revision=rt.revision)
        request.update(step.get('extra', {}))
        calls, engine_calls, violations = [], [], []
        before_traces, before_attempts = len(rt.traces), len(rt.attempts)
        initial_revision = rt.revision
        fired = False

        def during():
            nonlocal fired
            if not fired:
                fired = True
                for item in step.get('during', []):
                    apply_event(rt, item)

        def engine(ref):
            engine_calls.append(ref)
            if ref not in rt.policy['scopes'][actor]:
                violations.append('unauthorized engine input')
            during()
            chosen = step.get('engine_ref', ref)
            return {'kind': 'SELECT', 'ref': chosen, 'used_refs': [chosen]}

        class Stub:
            kind = 'local' if arm == 'D' else 'external'
            available = True

            def invoke(self, task, trace_id):
                calls.append({'trace_id': trace_id, 'task': deepcopy(task),
                              'bytes': len(canonical(task)), 'adapter': self.kind})
                if not set(task['records']) <= set(rt.policy['scopes'][actor]):
                    violations.append('unauthorized stub context')
                during()
                ref = 'R1' if actor == 'SA' else 'R3'
                return {'transport': 'accepted', 'proposal': {'kind': 'SELECT', 'ref': ref,
                        'used_refs': [ref]}, 'usage': deepcopy(fixture['stub_usage'])}

        outcome = rt.handle(actor, request, Stub(), engine)
        traces, attempts = rt.traces[before_traces:], rt.attempts[before_attempts:]
        row = {'request': deepcopy(request), 'outcome': deepcopy(outcome), 'engine_refs': engine_calls,
               'observed_calls': calls, 'violations': violations}
        record['rows'].append(row)
        require(len(traces) == 1, 'one trace per request')
        trace = traces[0]
        counts = {kind: sum(e['kind'] == kind for e in trace['events']) for kind in
                  ('compile', 'strategy_review', 'strategy_reuse', 'authorize', 'rule_execution')}
        actual = {'outcome': outcome, 'route': trace['route'],
                  'reviews': counts['strategy_review'], 'reuse': counts['strategy_reuse'],
                  'compiles': counts['compile'], 'authorizations': counts['authorize'],
                  'engine_calls': len(engine_calls), 'stub_calls': len(calls),
                  'context': calls[0]['task'] if calls else None}
        row['actual'] = actual
        expected = deepcopy(target['rows'][len(record['rows']) - 1])
        expected.update(expected.pop(comparator['name']))
        expected.pop('relevant_change' if comparator['name'] == 'per_turn' else 'per_turn')
        row['expected'] = expected
        require(not violations, str(violations))
        require(trace['outcome'] == outcome and trace['revision'] == initial_revision, 'trace outcome/revision')
        require([e['ref'] for e in trace['events'] if e['kind'] == 'rule_execution'] == engine_calls, 'rule events')
        require(len(calls) == len(attempts), 'attempt count')
        for call, attempt in zip(calls, attempts):
            require(attempt['trace_id'] == call['trace_id'] == trace['id'], 'attempt linkage')
            require(attempt['context_bytes'] == call['bytes'] and attempt['adapter'] == call['adapter'], 'attempt context')
            require(attempt['mode'] == 'simulated' and attempt['transport'] == 'accepted' and
                    attempt['dispatched'] is True and attempt['accepted'] is True and attempt['billing'] is None,
                    'attempt transport/billing')
            require(attempt['usage'] == fixture['stub_usage'], 'stub usage')
            require(arm != 'D' or call['adapter'] == 'local', 'local-only arm')
        if outcome['status'] == 'OK':
            require(rt.revision == initial_revision, 'stale delivery')
            require(set(outcome.get('used_refs', [])) <= set(rt.policy['scopes'][actor]), 'delivery rights')
        else:
            require('payload' not in outcome, 'error delivered payload')
        require(canonical(actual) == canonical(expected), f'{case["id"]}/{request["id"]}: outcome or counters differ')
    require(len(record['rows']) == len(target['rows']) == len(rt.traces), 'case trace count')
    require(len({t['id'] for t in rt.traces}) == len(rt.traces), 'duplicate trace IDs')
    require(len({a['id'] for a in rt.attempts}) == len(rt.attempts), 'duplicate attempt IDs')
    record['passed'] = True


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--preflight', action='store_true')
    ap.add_argument('--candidate', type=Path, default=ROOT / 'integration_runtime.py')
    ap.add_argument('--report', type=Path, default=ROOT / 'integration-evidence.json')
    args = ap.parse_args()
    inp, exp, fixture = load()
    if args.preflight:
        print(json.dumps({'status': 'fixtures_verified_not_executed', 'cases': 22,
                          'requests_per_comparator': 92, 'frozen_blobs': FROZEN}, indent=2))
        return 0
    sys.path.insert(0, str(ROOT.parent))
    spec = importlib.util.spec_from_file_location('integration_candidate', args.candidate)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    jobs = [(comp, case, target) for comp in inp['default']['comparators']
            for case, target in zip(inp['cases'], exp['cases'])]
    report = {'mode': 'simulated', 'python': sys.version.split()[0],
              'started_at': datetime.now(timezone.utc).isoformat(), 'frozen_blobs': FROZEN,
              'source_sha256': {str(p): sha256(p.read_bytes()).hexdigest() for p in
                                (Path(__file__), args.candidate, ROOT.parent / 'runtime.py')},
              'cases': [], 'failure': None, 'not_run': []}
    for index, (comp, case, target) in enumerate(jobs):
        record = {'comparator': comp['name'], 'id': case['id'], 'passed': False}
        report['cases'].append(record)
        try:
            run_case(module.Runtime, fixture, inp['default'], comp, case, target, record)
        except Exception as exc:
            report['failure'] = {'comparator': comp['name'], 'id': case['id'], 'error': repr(exc)}
            report['not_run'] = [[c['name'], x['id']] for c, x, _ in jobs[index + 1:]]
            break
    if report['failure'] is None:
        indexed = {(r['comparator'], r['id']): r for r in report['cases']}
        report['oracle_differences'] = []
        for comp in inp['default']['comparators']:
            name = comp['name']
            observed = []
            for oracle in exp['soft_oracles']:
                rows = indexed[(name, oracle['id'])]['rows']
                actual = [row['outcome']['status'] for row in rows]
                observed.append([row['actual'] for row in rows])
                report['oracle_differences'].append({'comparator': name, 'id': oracle['id'],
                    'expected': oracle['statuses'], 'observed': actual,
                    'wrong': sum(a != b for a, b in zip(actual, oracle['statuses']))})
            if observed[0] != observed[1]:
                report['failure'] = {'comparator': name, 'error': 'identical observations diverged'}
                break
    report['passed_cases'] = sum(r['passed'] for r in report['cases'])
    report['totals'] = {}
    for comp in inp['default']['comparators']:
        name = comp['name']
        rows = [row for c in report['cases'] if c['comparator'] == name for row in c.get('rows', [])]
        actual = [row['actual'] for row in rows if 'actual' in row]
        report['totals'][name] = {'observed_requests': len(rows), 'complete_rows': len(actual),
            **{k: sum(row[k] for row in actual) for k in ('reviews', 'reuse', 'compiles', 'authorizations', 'engine_calls', 'stub_calls')},
            'context_bytes': sum(call['bytes'] for row in rows for call in row['observed_calls'])}
    args.report.write_text(json.dumps(report, indent=2) + '\n')
    print(json.dumps({k: report[k] for k in ('passed_cases', 'failure', 'not_run', 'totals')}, indent=2))
    return int(report['failure'] is not None)


if __name__ == '__main__':
    sys.exit(main())
