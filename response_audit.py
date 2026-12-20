"""Audit structured incident summaries against a trusted event ledger."""
import json, sys
LEDGER={'A1':dict(service='billing',status='resolved',minutes=14),
        'A2':dict(service='checkout',status='active',minutes=8),
        'A3':dict(service='search',status='resolved',minutes=32)}
def audit(ticket, raw):
    try: obj=json.loads(raw)
    except (TypeError,ValueError): return ['invalid JSON']
    expected=LEDGER[ticket]
    if type(obj)!=dict or set(obj)!=set(expected)|{'source'}: return ['schema']
    errors=[]
    if obj['source']!=ticket: errors.append('citation')
    for key,value in expected.items():
        if type(obj[key])!=type(value) or obj[key]!=value: errors.append(key)
    return errors

if __name__=='__main__':
    for line in sys.stdin:
        row=json.loads(line)
        print(json.dumps({'ticket':row['ticket'],'errors':audit(row['ticket'],row['response'])}))
