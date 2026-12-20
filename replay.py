"""Replay simulated agent decisions. The runner never reads the grading key."""

def run(question, policy, budget=4):
    from benchmark import execute
    _, result, trace = execute(question, policy, budget)
    return result, trace

def baseline(q,m):
    if 'source' in m: return 'finish',m['source'][0]
    if 'hits' not in m: return 'search',q
    if not m['hits']: return 'abstain',None
    return 'read',m['hits'][0]

def retry(q,m):
    if 'hits' in m and not m['hits'] and 'too many requests' in q.lower():
        return 'search',q.lower().replace('too many requests','429')
    return baseline(q,m)

if __name__ == '__main__':
    from benchmark import benchmark
    benchmark()
