import unittest
from replay import run,baseline,retry
class Runner(unittest.TestCase):
    def test_budget(self):
        self.assertEqual(len(run('x',lambda q,m:('search',q),4)[1]),4)
    def test_bad_source(self):
        self.assertIsNone(run('x',lambda q,m:('read','DB01'))[0])
    def test_fake_citation(self):
        self.assertIsNone(run('x',lambda q,m:('finish','DB01'))[0])
    def test_retry(self):
        self.assertEqual(run('too many requests',retry,4)[0],'API02')
    def test_abstain(self):
        self.assertIsNone(run('concert tickets',baseline)[0])
