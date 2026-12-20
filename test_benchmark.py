import unittest
from unittest.mock import patch
from benchmark import execute,score,normalized,dev,baseline,retry
from runbooks import answer

class TestRunner(unittest.TestCase):
    def test_reject_invalid(self):
        for status in ('invalid','exhausted','answered'):
            self.assertFalse(score(status,None,None))

    def test_stale_citation(self):
        actions=iter([('search','429'),('read','API02'),('search','disk'),('finish','API02')])
        self.assertEqual(execute('q',lambda *_:next(actions))[0],'invalid')

    def test_scores(self):
        for policy,target in [(baseline,26),(retry,27),(normalized,28)]:
            self.assertEqual(sum(score(*execute(q,policy)[:2],key) for q,key in dev),target)

    @patch('urllib.request.urlopen')
    def test_empty_context(self,call):
        self.assertEqual(answer('lunch menu',True),{'status':'no evidence'})
        call.assert_not_called()

    @patch.dict('os.environ',{'OPENAI_API_KEY':'mock'})
    @patch('urllib.request.urlopen')
    def test_mock_generation(self,call):
        call.return_value.__enter__.return_value.read.return_value=b'{"choices":[{"message":{"content":"[API02]"}}]}'
        self.assertEqual(answer('429',True)['draft'],'[API02]')
        self.assertIn(b'API02',call.call_args.args[0].data)
