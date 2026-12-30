import json
import tempfile
import unittest
from unittest.mock import patch
from rag import Engine, parse_manual, cosine, ROOT, QUESTION

class PipelineTests(unittest.TestCase):
    def setUp(self):
        self.engine = Engine((ROOT/'data/demo-manual.html').read_text(),'demo-manual.html')
    def test_html_scripts_removed(self):
        chunks=parse_manual('<h2>Warning</h2><script>secret()</script><p>Check &amp; inspect.</p>')
        self.assertIn('Check & inspect.', chunks[0].text)
        self.assertNotIn('secret',chunks[0].text)
    def test_chunk_bounds_and_coverage(self):
        text=' '.join(f'word{i}' for i in range(500))
        chunks=parse_manual('<p>'+text+'</p>',size=200,overlap=30)
        self.assertTrue(all(len(c.text)<=200 for c in chunks))
        self.assertTrue(chunks[-1].text.endswith('word499'))
    def test_empty_document(self):
        with self.assertRaises(ValueError): parse_manual('<script>only script</script>')
    def test_course_typo_retrieves_filter(self):
        result=self.engine.ask(QUESTION)
        self.assertIn('Gasoline Particulate Filter Full', result['sources'][0]['text'])
        self.assertEqual(result['mode'],'demo')
    def test_unknown_topic_abstains(self):
        result=self.engine.ask('quantum entanglement superconductors')
        self.assertEqual(result['sources'],[])
    def test_cosine(self):
        self.assertAlmostEqual(cosine([1,0],[1,0]),1)
        self.assertEqual(cosine([0,0],[1,0]),0)
    def test_embedding_cache_reused(self):
        with tempfile.TemporaryDirectory() as directory:
            self.engine.cache_dir=__import__('pathlib').Path(directory)
            with patch('rag.embed',return_value=[[1,0]]*len(self.engine.chunks)) as fake:
                self.engine.vectors(); self.engine.vectors()
                self.assertEqual(fake.call_count,1)
    def test_openai_request_and_citations(self):
        response={'output':[{'type':'message','content':[{'type':'output_text','text':'Fictional demo: consult the correct manual. [S1]'}]}]}
        with patch('rag.embed',return_value=[[1,0]]),patch.object(self.engine,'vectors',return_value=[[1,0]]*len(self.engine.chunks)),patch('rag.api',return_value=response) as call:
            result=self.engine.ask(QUESTION,'openai')
            self.assertIn('[S1]',result['answer'])
            self.assertFalse(call.call_args.args[1]['store'])
    def test_invalid_citation_rejected(self):
        response={'output':[{'type':'message','content':[{'type':'output_text','text':'Advice [S999]'}]}]}
        with patch('rag.embed',return_value=[[1,0]]),patch.object(self.engine,'vectors',return_value=[[1,0]]*len(self.engine.chunks)),patch('rag.api',return_value=response):
            with self.assertRaises(ValueError): self.engine.ask(QUESTION,'openai')

if __name__=='__main__': unittest.main()
