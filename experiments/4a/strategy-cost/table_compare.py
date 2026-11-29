"""Frozen supplementary direct-table comparator; preserve original benchmark."""
import json
import random
import statistics
from hashlib import sha256
from pathlib import Path
from time import perf_counter_ns
from benchmark import execute, load

ROOT = Path(__file__).resolve().parent
ARMS = ['index_direct', 'index_relevant', 'table_direct', 'table_relevant']


def build_table(rules):
    winners = {}
    for rule in rules:
        kind, flag, threshold, priority, ref, route = rule
        for level in range(threshold, 4):
            key = (kind, flag, level)
            prior = winners.get(key)
            if prior is None or priority > prior[0]:
                winners[key] = (priority, ('OK', ref, route))
    return {key: value[1] for key, value in winners.items()}


def table_execute(case, policies, arm, window):
    cache={}; table={}; indexed_revision=None; outcomes=[]
    reused=arm.endswith('relevant')
    for record in case['input']:
        actor,scope,session,kind,level,flag,cue,noise,policy,source,anchor=record
        if actor not in ('SA','SB') or scope!=actor:
            outcomes.append(('DENY',)); continue
        if not (type(session) is str and session and type(kind) is int and 0<=kind<case['kinds']
                and type(level) is int and 0<=level<=3 and type(flag) is int and flag in (0,1)
                and type(cue) is str and cue in ('X','Y') and type(noise) is int and noise>=0
                and type(policy) is int and policy in policies and type(source) is int and source>=1
                and type(anchor) is int and anchor>=1):
            cache.clear(); outcomes.append(('UNKNOWN',)); continue
        if policy!=indexed_revision:
            table=build_table(policies[policy]); indexed_revision=policy
        if reused:
            scope_key=(actor,scope,session)
            deps=(kind,level,flag,policy,source,anchor)
            previous=cache.get(scope_key)
            if previous and previous[0]==deps and previous[2]>0:
                result=previous[1]; cache[scope_key]=(deps,result,previous[2]-1)
                outcomes.append(result); continue
        result=table.get((kind,flag,level),('UNKNOWN',))
        if reused: cache[scope_key]=(deps,result,window-1)
        outcomes.append(result)
    return outcomes


def run_arm(case, policies, arm, window):
    if arm.startswith('index_'):
        return execute(case,policies,arm,window)[0]
    return table_execute(case,policies,arm,window)


def main():
    spec, fixture=load()
    policies={n:{p['policy']:p['rules'] for p in fixture['policies'] if p['kinds']==n} for n in spec['kinds']}
    rng=random.Random(4702)
    report={'arms':ARMS,'unit':'ns_per_4_sequences_of_240_requests','cases':[],
            'source_sha256':sha256(Path(__file__).read_bytes()).hexdigest(),
            'base_sha256':sha256((ROOT/'benchmark.py').read_bytes()).hexdigest()}
    # All checks before timing. Expected output is inaccessible to execution functions.
    for case in fixture['cases']:
        expected=list(map(tuple,case['expected'])); p=policies[case['kinds']]
        for arm in ARMS:
            assert run_arm(case,p,arm,spec['window'])==expected,(case['id'],arm)
    for case in fixture['cases']:
        expected=list(map(tuple,case['expected'])); p=policies[case['kinds']]
        raw={arm:[] for arm in ARMS}; orders=[]
        for arm in ARMS:
            for _ in range(spec['warmup_blocks']): run_arm(case,p,arm,spec['window'])
        for _ in range(spec['rounds']):
            order=ARMS.copy();rng.shuffle(order);orders.append(''.join(str(ARMS.index(a)) for a in order))
            for arm in order:
                start=perf_counter_ns()
                for _ in range(spec['blocks']): result=run_arm(case,p,arm,spec['window'])
                elapsed=perf_counter_ns()-start
                assert result==expected
                raw[arm].append(elapsed)
        med={a:statistics.median(raw[a])/(spec['blocks']*len(expected)) for a in ARMS}
        report['cases'].append([case['id'],orders,*[raw[a] for a in ARMS]])
        print(case['id'],' '.join(f'{a}={med[a]:.0f}ns' for a in ARMS),flush=True)
    report['passed_arm_cases']=len(fixture['cases'])*len(ARMS)
    report['timed_requests']=len(fixture['cases'])*len(ARMS)*spec['turns']*spec['blocks']*spec['rounds']
    (ROOT/'table-evidence.json').write_text(json.dumps(report,separators=(',',':'))+'\n')
    print('passed_arm_cases',report['passed_arm_cases'],'timed_requests',report['timed_requests'])


if __name__=='__main__':
    if not __debug__: raise RuntimeError('assertions must be enabled')
    main()
