import unittest
from claude_check import check


class ClaudeCheck(unittest.TestCase):
    def setUp(self):
        self.issuer = {'client_id_metadata_document_supported': True,
                       'token_endpoint_auth_methods_supported': ['none']}
        self.tools = {'tools': [{'title': 'Read note', 'annotations': {'readOnlyHint': True}}]}

    def test_discovery(self):
        self.assertEqual(check(self.issuer, {'result': self.tools}), (['public CIMD'], []))
        self.assertEqual(check({'registration_endpoint': 'https://example.org/register'},
                               self.tools), (['DCR'], []))
        for issuer in ({}, {'token_endpoint_auth_methods_supported': ['none']},
                       {'client_id_metadata_document_supported': True},
                       {'registration_endpoint': 'http://example.org/register'}):
            routes, issues = check(issuer, self.tools)
            self.assertFalse(routes)
            self.assertTrue(issues)

    def test_catalog(self):
        for catalog in ({}, {'tools': []}, dict(self.tools, nextCursor='more'),
                        {'tools': [{'title': 'A', 'annotations': {'readOnlyHint': 'true'}}]},
                        {'tools': [{'annotations': {'destructiveHint': False}}]}):
            self.assertTrue(check(self.issuer, catalog)[1])
        self.assertFalse(check(self.issuer, {'tools': [
            {'title': 'Append note', 'annotations': {'destructiveHint': False}}]})[1])
