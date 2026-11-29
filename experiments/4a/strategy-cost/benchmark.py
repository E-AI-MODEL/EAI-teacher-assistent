"""Isolated neutral rule-selection benchmark; no external services."""
import json
import random
import statistics
import platform
import sys
from collections import Counter
from hashlib import sha1, sha256
from pathlib import Path
from time import perf_counter_ns

ROOT = Path(__file__).resolve().parent
FROZEN = {'spec.json':'105a73f4b2da799d37ac6d2facc808afccc497ed',
          'fixture.json':'cc25c90657c3b5aa28efd903a87d313ff1744a2c'}


def load():
    docs=[]
    for name, expected in FROZEN.items():
        data=(ROOT/name).read_bytes()
        if sha1(f'blob {len(data)}\0'.encode()+data).hexdigest()!=expected:
            raise ValueError(f'changed fixture: {name}')
        docs.append(json.loads(data))
    return docs


def select(rules, kind, level, flag):
    best = None
    for rule in rules:
        if rule[0] == kind and rule[1] == flag and rule[2] <= level:
            if best is None or rule[3] > best[3]:
                best = rule
    return ('OK', best[4], best[5]) if best is not None else ('UNKNOWN',)


def execute(case, policies, arm, window, *, count=False, omit=None, incoming=None):
    cache={}; index={}; indexed_revision=None; outcomes=[]
    indexed=arm.startswith('index_'); reused=arm.endswith('relevant') or arm.endswith('full_hash')
    full_hash=arm.endswith('full_hash'); stats=Counter() if count else None
    for record in case['input'] if incoming is None else incoming:
        actor,scope,session,kind,level,flag,cue,noise,policy,source,anchor=record
        if count: stats['authorizations']+=1
        # Same checks in every arm. Actor and revisions are trusted fixture inputs.
        if actor not in ('SA','SB') or scope!=actor:
            outcomes.append(('DENY',)); continue
        if not (type(session) is str and session and type(kind) is int and 0<=kind<case['kinds']
                and type(level) is int and 0<=level<=3 and type(flag) is int and flag in (0,1)
                and type(cue) is str and cue in ('X','Y') and type(noise) is int and noise>=0
                and type(policy) is int and policy in policies and type(source) is int and source>=1
                and type(anchor) is int and anchor>=1):
            cache.clear(); outcomes.append(('UNKNOWN',)); continue
        if indexed and policy!=indexed_revision:
            index={}
            for rule in policies[policy]:
                index.setdefault(rule[0],[]).append(rule)
            indexed_revision=policy
            if count:
                stats['index_builds']+=1; stats['index_build_rule_visits']+=len(policies[policy])
        if reused:
            scope_key=(actor,scope,session)
            if full_hash:
                deps=sha256(json.dumps(record,separators=(',',':'),ensure_ascii=False).encode()).digest()
            else:
                deps=(kind,level,flag,policy,source,anchor)
                if omit is not None:
                    idx={'level':1,'policy':3}[omit]
                    deps=deps[:idx]+deps[idx+1:]
            previous=cache.get(scope_key)
            if previous and previous[0]==deps and previous[2]>0:
                result=previous[1]; cache[scope_key]=(deps,result,previous[2]-1)
                if count: stats['hits']+=1
                outcomes.append(result); continue
        group=index.get(kind,()) if indexed else policies[policy]
        result=select(group,kind,level,flag)
        if count:
            stats['reviews']+=1; stats['rule_visits']+=len(group)
        if reused: cache[scope_key]=(deps,result,window-1)
        outcomes.append(result)
    return outcomes, dict(stats) if count else None


def median(xs):
    return statistics.median(xs)


def main():
    spec, fixture=load()
    assert fixture['schema']==spec['schema']
    cases=fixture['cases']; arms=spec['arms']; window=spec['window']
    policies={n:{p['policy']:p['rules'] for p in fixture['policies'] if p['kinds']==n} for n in spec['kinds']}
    report={'schema':spec['schema'],'frozen':FROZEN,'source_sha256':sha256(Path(__file__).read_bytes()).hexdigest(),
            'python':sys.version,'platform':platform.platform(),'timing_unit':'ns_per_sequence_block',
            'spec':spec,'cases':[],'negative_controls':[]}
    # Check all hard outputs and separately instrument exact work before any timing.
    for case in cases:
        expected=list(map(tuple,case['expected'])); p=policies[case['kinds']]
        record={'id':case['id'],'requests':len(expected),'arms':{}}
        report['cases'].append(record)
        for arm in arms:
            actual, stats=execute(case,p,arm,window,count=True)
            assert actual==expected,(case['id'],arm,next((i for i,(x,y) in enumerate(zip(actual,expected)) if x!=y),None))
            valid=sum(x[0]=='OK' for x in expected)
            assert stats.get('reviews',0)+stats.get('hits',0)==valid
            assert stats['authorizations']==len(expected)
            record['arms'][arm]={'counts':stats,'raw_ns':[]}
        # A missing level must be detected by at least one frozen case.
        bad,_=execute(case,p,'index_relevant',window,omit='level')
        n=sum(x!=y for x,y in zip(bad,expected))
        if n: report['negative_controls'].append({'case':case['id'],'omitted':'level','mismatches':n})
    assert report['negative_controls'], 'missing-level control was not detected'
    # Separate narrow diagnostic: frozen boundary sequences confound policy with anchor.
    # Keep every frozen expectation unchanged. Change policy alone while a cache entry is live.
    case=cases[0]; p=policies[1]; a=case['input'][0].copy(); b=a.copy(); b[8]=2
    pair=[a,b]; want=[('OK','1:0:0:2','PROCEED'),('OK','2:0:0:2','CLARIFY')]
    good,_=execute(case,p,'index_relevant',window,incoming=pair)
    bad,_=execute(case,p,'index_relevant',window,omit='policy',incoming=pair)
    assert good==want and bad!=want
    report['negative_controls'].append({'case':'additional_policy_only_pair','omitted':'policy','expected':want,'observed_mutant':bad,'mismatches':sum(x!=y for x,y in zip(bad,want))})
    rng=random.Random(spec['seed'])
    for case, rec in zip(cases,report['cases']):
        p=policies[case['kinds']]; expected=list(map(tuple,case['expected']))
        for arm in arms:
            for _ in range(spec['warmup_blocks']): execute(case,p,arm,window)
        rec['orders']=[]
        for _ in range(spec['rounds']):
            order=list(arms);rng.shuffle(order);rec['orders'].append(order)
            for arm in order:
                start=perf_counter_ns()
                for _ in range(spec['blocks']): result,_=execute(case,p,arm,window)
                elapsed=perf_counter_ns()-start
                assert result==expected
                rec['arms'][arm]['raw_ns'].append(elapsed)
        for arm in arms:
            raw=rec['arms'][arm]['raw_ns'];rec['arms'][arm]['median_ns_per_request']=median(raw)/(spec['blocks']*len(expected))
            rec['arms'][arm]['min_ns_per_request']=min(raw)/(spec['blocks']*len(expected))
            rec['arms'][arm]['max_ns_per_request']=max(raw)/(spec['blocks']*len(expected))
            paired=[a/b for a,b in zip(rec['arms']['index_direct']['raw_ns'],raw)]
            rec['arms'][arm]['paired_speed_vs_index_direct']=[median(paired),min(paired),max(paired)]
        print(rec['id'], ' '.join(f'{arm}={rec["arms"][arm]["median_ns_per_request"]:.0f}ns' for arm in arms),flush=True)
    report['passed_arm_cases']=len(cases)*len(arms)
    report['requests_per_arm']=sum(len(c['input']) for c in cases)
    report['timed_requests']=report['requests_per_arm']*len(arms)*spec['rounds']*spec['blocks']
    report['counts']={arm:dict(sum((Counter(r['arms'][arm]['counts']) for r in report['cases']),Counter())) for arm in arms}
    (ROOT/'evidence.json').write_text(json.dumps(report,separators=(',',':'))+'\n')
    print(json.dumps({k:report[k] for k in ('passed_arm_cases','requests_per_arm','timed_requests','counts','negative_controls')},indent=2))


if __name__=='__main__':
    if not __debug__: raise RuntimeError('assertions must be enabled')
    main()
