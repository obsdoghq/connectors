"""Offline regression tests. These do not exercise a live AI host."""
import unittest
from pathlib import Path
from build import read_files, packages, openai_candidate
from evals.score import score
import io
import json
import zipfile


class ReviewTests(unittest.TestCase):
    def test_candidate_and_rejected_inputs(self):
        bundles=packages(read_files())
        args=['https://example.org/mcp','https://example.org/auth','https://example.org/token','example-id']
        candidate=openai_candidate(bundles['chatgpt.zip'],*args,issuer='https://example.org/issuer')
        with zipfile.ZipFile(io.BytesIO(candidate)) as z:
            self.assertEqual(len(z.namelist()), 7)
            auth=json.loads(z.read('mcp.json'))['mcpServers']['obsdog']['extensions']['com.openai']['auth']
            self.assertEqual(auth['client'], {'mode':'provided','clientId':'example-id','tokenEndpointAuthMethod':'none'})
            self.assertEqual(auth['resource'], args[0])
            self.assertEqual(auth['baseScopes'], ['knowledge:read'])
            self.assertEqual(auth['defaultScopes'], [])
            self.assertEqual(auth['authorizationServerBase'], 'https://example.org/issuer')
        for idx,bad in enumerate(['http://example.org','https://example.org/?x=1','https://u:p@example.org','']):
            v=args[:]
            v[idx]=bad
            try: openai_candidate(bundles['chatgpt.zip'],*v)
            except ValueError: continue
            raise AssertionError(idx)

    def test_codex_format_matches_portal_package_contract(self):
        base=packages(read_files())['chatgpt.zip']
        candidate=openai_candidate(base,'https://example.org/mcp','https://example.org/auth',
                                    'https://example.org/token','example-client',
                                    issuer='https://example.org/issuer',output_format='codex')
        with zipfile.ZipFile(io.BytesIO(candidate)) as z:
            self.assertEqual(len(z.namelist()),7)
            manifest=json.loads(z.read('.codex-plugin/plugin.json'))
            self.assertEqual(manifest['skills'],'./skills/')
            self.assertEqual(manifest['mcpServers'],'./.mcp.json')
            self.assertEqual(len(manifest['interface']['capabilities']),3)
            self.assertNotIn('interface',manifest['extensions']['com.openai'])
            config=json.loads(z.read('.mcp.json'))
            self.assertNotIn('$schema',config)
            entry=config['mcpServers']['obsdog']
            self.assertNotIn('type',entry)
            auth=entry['extensions']['com.openai']['auth']
            self.assertEqual(auth['baseScopes'],['knowledge:read'])
            self.assertEqual(auth['client']['tokenEndpointAuthMethod'],'none')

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

    def test_directory_fields_in_connected_candidate(self):
        files = read_files()
        base = packages(files)['chatgpt.zip']
        with zipfile.ZipFile(io.BytesIO(base)) as z:
            self.assertNotIn('review', json.loads(z.read('plugin.json'))['extensions']['com.openai'])
        candidate = openai_candidate(base, 'https://example.org/mcp', 'https://example.org/auth',
                                     'https://example.org/token', 'example-client')
        with zipfile.ZipFile(io.BytesIO(candidate)) as z:
            self.assertEqual(len(set(z.namelist())), len(z.namelist()))
            ext = json.loads(z.read('plugin.json'))['extensions']['com.openai']
            ui = ext['interface']
            self.assertLessEqual(len(ui['shortDescription']), 30)
            for field in ('websiteURL', 'supportURL', 'privacyPolicyURL', 'termsOfServiceURL'):
                self.assertTrue(ui[field].startswith('https://'))
            self.assertTrue(ext['publication']['release_notes'])
            cases = ext['review']['test_cases']
            self.assertEqual([len(cases[k]) for k in ('positive', 'negative')], [5, 3])
            prompts = {c['prompt'] for group in cases.values() for c in group}
            self.assertEqual(len(prompts), 8)
            for prompt in prompts:
                self.assertIn(prompt, (Path(__file__).parent/'docs/review.md').read_text(encoding='utf8'))
            for case in cases['positive']:
                self.assertTrue(case['expected_behavior'] and case['tools_triggered'])
