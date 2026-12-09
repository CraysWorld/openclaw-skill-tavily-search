import importlib.util
import pathlib
import socket
import unittest
from unittest import mock

script=pathlib.Path(__file__).resolve().parents[1]/'tavily-search/scripts/tavily_search.py'
spec=importlib.util.spec_from_file_location('hosted_original',script)
tavily=importlib.util.module_from_spec(spec);spec.loader.exec_module(tavily)

class Hosted(unittest.TestCase):
    def test_explicit_transport_never_loads_key_or_calls_request_or_network(self):
        calls=[]
        def transport(payload):
            calls.append(payload)
            return {'answer':'A','results':[{'title':'T','url':'https://example.org','content':'C','score':.9}]}
        with mock.patch.object(tavily,'load_key',side_effect=AssertionError('key')),mock.patch.object(tavily.urllib.request,'Request',side_effect=AssertionError('request')),mock.patch.object(tavily,'_request_json',side_effect=AssertionError('http')),mock.patch.object(socket,'socket',side_effect=AssertionError('network')):
            result=tavily.tavily_search(' public q ',2,True,'advanced',topic='news',time_range='week',include_domains=['Example.ORG','example.org'],exclude_domains=['SPAM.test'],_transport=transport)
        self.assertEqual(len(calls),1)
        self.assertEqual(calls[0],{'query':'public q','max_results':2,'search_depth':'advanced','topic':'news','include_answer':True,'include_images':False,'include_raw_content':False,'time_range':'week','include_domains':['example.org'],'exclude_domains':['spam.test']})
        self.assertEqual(tavily.to_brave_like(result),{'query':'public q','answer':'A','results':[{'title':'T','url':'https://example.org','snippet':'C','score':.9}]})

    def test_no_answer_and_invalid_hosted_response(self):
        self.assertEqual(tavily.tavily_search('q',1,False,'basic',_transport=lambda _: {'answer':'ignored','results':[]}),{'query':'q','results':[]})
        with self.assertRaises(tavily.TavilySearchError):
            tavily.tavily_search('q',1,False,'basic',_transport=lambda _: [])

if __name__=='__main__':unittest.main()
