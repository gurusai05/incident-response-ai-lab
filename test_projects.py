import unittest,json
from response_audit import LEDGER,audit
from runbooks import answer
class Checks(unittest.TestCase):
    def test_unknown(self):
        self.assertEqual(answer('lunch menu')['status'],'no evidence')
    def test_source(self):
        self.assertIn('API02',answer('429')['sources'])
def case(ticket,kind):
    def check(self):
        obj=dict(LEDGER[ticket],source=ticket)
        if kind=='citation': obj['source']='Z9'
        if kind=='schema': del obj['status']
        if kind=='status': obj['status']='pending'
        if kind=='minutes': obj['minutes']=str(obj['minutes'])
        if kind=='service': obj['service']='mail'
        raw='{' if kind=='invalid JSON' else json.dumps(obj)
        self.assertEqual(audit(ticket,raw),[] if kind=='valid' else [kind])
    return check
for key in LEDGER:
    for kind in ['valid','citation','schema','status','minutes','service','invalid JSON']:
        setattr(Checks,'test_'+key+'_'+kind.replace(' ','_'),case(key,kind))
