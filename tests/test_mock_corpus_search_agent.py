import unittest
from mock_corpus_search_agent import *
class T(unittest.TestCase):
 def setUp(self): self.c=Corpus()
 def test_top_hit(self): self.assertEqual(self.c.search("deep sleep")[0]["id"],"d1")
 def test_empty(self): self.assertRaises(ValueError,self.c.search,"")
 def test_no_match(self): self.assertEqual(self.c.search("quantumflux"),[])
 def test_k_limit(self): self.assertLessEqual(len(self.c.search("battery sensor power",k=2)),2)
 def test_scores_sorted(self):
  s=[h["score"] for h in self.c.search("battery current")]
  self.assertEqual(s,sorted(s,reverse=True))
 def test_idf_rare_higher(self): self.assertGreater(self.c.idf("lora"),self.c.idf("battery"))
 def test_tok(self): self.assertEqual(tok("I2C, SDA!"),["i2c","sda"])
if __name__=="__main__": unittest.main()
