"""Compare deterministic routing strategies with explicit stop reasons."""
import json
import re
from pathlib import Path
from replay import baseline, retry
from evaluate import queries
from runbooks import retrieve, DOCS

def normalized(q, memory):
    q = re.sub(r'\bout of storage\b', 'disk full', q, flags=re.I)
    return retry(q, memory)

def execute(q, policy, budget=4):
    state, trace = {}, []
    for _ in range(budget):
        # Do not give the policy mutable access to evidence.
        action, arg = policy(q, dict(state))
        event = dict(action=action, argument=arg)
        trace.append(event)
        if action == 'search' and isinstance(arg, str):
            state.clear()
            event['scores'] = retrieve(arg)
            state['hits'] = tuple(key for key, _ in event['scores'])
        elif action == 'read' and arg in state.get('hits', ()):
            state['source'] = (arg, DOCS[arg])
        elif action == 'finish' and 'source' in state and arg == state['source'][0]:
            return 'answered', arg, trace
        elif action == 'abstain' and state.get('hits') == ():
            return 'abstained', None, trace
        else:
            return 'invalid', None, trace
    return 'exhausted', None, trace

def score(status, result, expected):
    return status == ('abstained' if expected is None else 'answered') and result == expected

dev = [(q,k) for k,qs in queries.items() for q in qs] + [
    ('too many requests','API02'), ('out of storage','SYS01'),
    ('lunch menu',None), ('concert tickets',None)]
challenge = [
    ('The volume has zero bytes remaining','SYS01'),('Database pool at capacity','DB01'),
    ('Server rejected requests with HTTP 429','API02'),('Hostname lookup is broken','NET01'),
    ('Certificate renewal stopped','NET02'),('Queue workers falling behind','JOB01'),
    ('Memory ceiling exceeded','SYS02'),('How do I inspect a query plan?','DB02'),
    ('Which bus goes downtown?',None),('What is the tax rate?',None),
    ('How do I book a hotel?',None),('How do I renew my membership?',None)]

def benchmark():
    rows=[]
    for suite,cases in [('development',dev),('challenge',challenge)]:
        for policy in [baseline,retry,normalized]:
            batch=[]
            for q,key in cases:
                status,result,trace=execute(q,policy)
                batch.append(dict(suite=suite,policy=policy.__name__,question=q,expected=key,
                                  status=status,result=result,correct=score(status,result,key),trace=trace))
            print(suite,policy.__name__,sum(r['correct'] for r in batch),'/',len(batch))
            rows.extend(batch)
    return rows

if __name__ == '__main__':
    Path('runs.json').write_text(json.dumps(benchmark(),indent=2)+'\n',encoding='utf8')
