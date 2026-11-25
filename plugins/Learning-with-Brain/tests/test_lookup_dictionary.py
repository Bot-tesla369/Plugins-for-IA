"""Verify lexical evidence boundaries, partial failures and real bundled data."""

import io
import sys
import tarfile
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
from lookup_dictionary import RESOURCES, lookup


class LookupTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        xml = '''<TEI xmlns="http://www.tei-c.org/ns/1.0"><text><body>
          <entry><form><orth>bank</orth></form><gramGrp><pos>n</pos></gramGrp>
            <sense><cit type="trans"><quote>banco</quote></cit>
              <sense><def>financial institution</def></sense></sense>
            <sense><cit type="trans"><quote>orilla</quote></cit>
              <sense><def>edge of a river</def></sense></sense></entry>
          <entry><form><orth>bank on</orth></form>
            <sense><cit type="trans"><quote>contar con</quote></cit></sense></entry>
          <entry><form><orth>café</orth></form>
            <sense><cit type="trans"><quote>cafetería</quote></cit></sense></entry>
          <entry><form><orth>give up</orth></form>
            <sense><cit type="trans"><quote>rendirse</quote></cit></sense></entry>
        </body></text></TEI>'''
        filename, member = RESOURCES['eng-spa']
        with tarfile.open(self.root / filename, 'w:xz') as archive:
            data = xml.encode()
            info = tarfile.TarInfo(member)
            info.size = len(data)
            archive.addfile(info, io.BytesIO(data))
        (self.root / RESOURCES['wordnet'][0]).write_text(
            "bank [n]\n  1. financial institution\n\n"
            "bank on [v]\n  1. rely upon\n\n"
            "shore [n]\n  1. river bank\n", encoding='utf-8')

    def test_exact_headword_preserves_senses_and_unicode(self):
        result = lookup(['BANK', '  give   up ', 'ban', 'cafe\u0301'], ['eng-spa'], self.root)
        bank, phrase, missing, accent = result['results']
        records = bank['evidence']['eng-spa']['records']
        self.assertEqual(len(records), 1)
        self.assertEqual(len(records[0]['senses_xml']), 2)
        self.assertIn('banco', records[0]['senses_xml'][0])
        self.assertNotIn('orilla', records[0]['senses_xml'][0])
        self.assertIn('orilla', records[0]['senses_xml'][1])
        self.assertIn('rendirse', phrase['evidence']['eng-spa']['records'][0]['senses_xml'][0])
        self.assertEqual(missing['evidence']['eng-spa']['status'], 'not_found')
        self.assertIn('cafetería', accent['evidence']['eng-spa']['records'][0]['senses_xml'][0])

    def test_wordnet_mentions_do_not_become_headword_hits(self):
        result = lookup(['bank', 'river', 'bank on'], ['wordnet'], self.root)['results']
        self.assertEqual(len(result[0]['evidence']['wordnet']['records']), 1)
        self.assertEqual(result[1]['evidence']['wordnet']['status'], 'not_found')
        self.assertEqual(result[2]['evidence']['wordnet']['records'][0]['line'], 4)

    def test_unavailable_is_distinct_from_not_found(self):
        result = lookup(['bank'], ['eng-spa', 'spa-eng'], self.root)
        self.assertEqual(result['results'][0]['evidence']['eng-spa']['status'], 'found')
        self.assertEqual(result['results'][0]['evidence']['spa-eng']['status'], 'unavailable')
        (self.root / RESOURCES['eng-spa'][0]).write_bytes(b'broken archive')
        result = lookup(['bank'], ['eng-spa'], self.root)
        self.assertEqual(result['sources']['eng-spa']['status'], 'unavailable')

    def test_invalid_input(self):
        for terms in ([], [''], ['bank', 12], 'bank', {}):
            with self.subTest(terms=terms), self.assertRaises(ValueError):
                lookup(terms, ['eng-spa'], self.root)

    def test_bundled_resources_and_reverse_direction(self):
        root = Path(__file__).resolve().parents[1] / 'dictionaries'
        result = lookup(['bank', 'give up', 'casa', 'zzzz_nonexistent_entry'],
                        list(RESOURCES), root)
        self.assertTrue(all(s['status'] == 'checked' for s in result['sources'].values()))
        bank, phrase, casa, absent = result['results']
        for resource in ('eng-spa', 'wordnet'):
            self.assertEqual(bank['evidence'][resource]['status'], 'found')
            self.assertEqual(phrase['evidence'][resource]['status'], 'found')
        self.assertEqual(casa['evidence']['spa-eng']['status'], 'found')
        self.assertTrue(all(e['status'] == 'not_found' for e in absent['evidence'].values()))


if __name__ == '__main__':
    unittest.main()
