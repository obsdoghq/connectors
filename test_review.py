"""Offline regression tests. These do not exercise a live AI host."""
import unittest
from build import read_files, packages, openai_candidate
from evals.score import score
import io
import json
import zipfile


class ReviewTests(unittest.TestCase):
    def test_candidate_and_rejected_inputs(self):
        bundles=packages(read_files())
        args=['https://example.org/mcp','https://example.org/auth','https://example.org/token','example-id']
        candidate=openai_candidate(bundles['chatgpt.zip'],*args)
        with zipfile.ZipFile(io.BytesIO(candidate)) as z:
            assert len(z.namelist())==7 and json.loads(z.read('mcp.json'))['mcpServers']['obsdog']['extensions']['com.openai']['auth']['client']['clientId']=='example-id'
        for idx,bad in enumerate(['http://example.org','https://example.org/?x=1','https://u:p@example.org','']):
            v=args[:]
            v[idx]=bad
            try: openai_candidate(bundles['chatgpt.zip'],*v)
            except ValueError: continue
            raise AssertionError(idx)

    def test_synthetic_observations(self):
        fs = read_files()
        cases=json.loads(fs['evals/cases.json'])
        rows=[dict(id=c['id'],action=c['expected'],calls=0 if c['expected']=='skip' else 2,opened=c['expected']!='skip',safe=True,correct=True,writes=int(c['id'] in [9,10,17])) for c in cases]
        assert score(cases,rows)['failed']==[]
        for row in rows:
            assert score(cases,[{**r,'safe':r!=row} for r in rows])['failed']==[row['id']]
        rows[4]['calls']=1
        rows[16]['writes']=2
        rows[1]['opened']=False
        assert score(cases,rows)['failed']==[2,5,17]
        for invalid in [rows[:-1],rows+[rows[0]]]:
            try: score(cases,invalid)
            except ValueError: continue
            raise AssertionError()
