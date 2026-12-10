"""Executable synthetic-only validation for the bounded data foundation profiler."""
import hashlib
import csv
import tempfile
import unittest
from pathlib import Path
from profile_csv import profile, main


class TestProfileCsv(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.path = Path(self.temp.name) / 'sample.csv'

    def write(self, text):
        self.path.write_bytes(text.encode('utf-8'))

    def run_profile(self, **kwargs):
        return profile(self.path, source_id='SYNTHETIC', release='v1', key=['company', 'year'], **kwargs)

    def test_counts_and_missing_keys(self):
        self.write('company,year,amount\nA,2025,10\nA,2025,\nB,2025,0\n,2025,7\n')
        p = self.run_profile()
        self.assertEqual(p['row_count'], 4)
        self.assertEqual(p['missing']['amount']['count'], 1)
        self.assertEqual(p['missing']['company']['rate'], .25)
        self.assertEqual(p['key']['complete_rows'], 3)
        self.assertEqual(p['key']['missing_rows'], 1)
        self.assertEqual(p['key']['duplicate_excess'], 1)
        self.assertAlmostEqual(p['key']['duplicate_excess_rate'], 1/3)
        self.assertEqual(p['missing']['amount']['count'], 1)  # numeric zero isn't missing
        self.assertEqual(p['sha256'], hashlib.sha256(self.path.read_bytes()).hexdigest())

    def test_empty_file_with_header(self):
        self.write('company,year,amount\n')
        p = self.run_profile()
        self.assertEqual(p['row_count'], 0)
        self.assertIsNone(p['missing']['amount']['rate'])
        self.assertIsNone(p['key']['duplicate_excess_rate'])

    def test_reject_unknown_key(self):
        self.write('company,amount\nA,3\n')
        with self.assertRaisesRegex(ValueError, 'Unknown key'):
            self.run_profile()

    def test_reject_duplicate_headers(self):
        self.write('company,year,year\nA,2025,2025\n')
        with self.assertRaisesRegex(ValueError, 'duplicate'):
            self.run_profile()

    def test_reject_extra_fields(self):
        self.write('company,year,amount\nA,2025,12,extra\n')
        with self.assertRaisesRegex(ValueError, 'extra fields'):
            self.run_profile()

    def test_expected_checksum_failure(self):
        self.write('company,year\nA,2025\n')
        with self.assertRaisesRegex(ValueError, 'SHA-256 mismatch'):
            self.run_profile(expected_sha256='0' * 64)

    def test_nondefault_delimiter(self):
        self.write('company;year;amount\nA;2025;10\n')
        p = self.run_profile(delimiter=';')
        self.assertEqual(p['row_count'], 1)

    def test_no_key_allowed(self):
        self.write('company,year\nA,2025\n')
        p = profile(self.path, source_id='SYNTHETIC', release='v1', key=[])
        self.assertIsNone(p['key']['duplicate_excess'])

    def test_reserved_header_is_ordinary(self):
        self.write('company,year,__extra_fields__\nA,2025,x\n')
        self.assertEqual(self.run_profile()['row_count'], 1)

    def test_whitespace_header_rejected(self):
        self.write('company,year,  \nA,2025,x\n')
        with self.assertRaises(ValueError):
            self.run_profile()

    def test_unclosed_quote_rejected(self):
        self.write('company,year\n"A,2025\n')
        with self.assertRaises(csv.Error):
            self.run_profile()

    def test_output_cannot_overwrite_source(self):
        self.write('company,year\nA,2025\n')
        original = self.path.read_bytes()
        with self.assertRaises(SystemExit):
            main([str(self.path), '--source-id', 'SYNTHETIC', '--release', 'v1', '--output', str(self.path)])
        self.assertEqual(self.path.read_bytes(), original)

    def test_byte_limit(self):
        self.write('company,year\nA,2025\n')
        size = self.path.stat().st_size
        self.assertEqual(self.run_profile(max_bytes=size)['input_bytes'], size)
        with self.assertRaisesRegex(ValueError, 'byte limit'):
            self.run_profile(max_bytes=size-1)

    def test_key_limit(self):
        self.write('company,year\nA,2025\nA,2025\nB,2025\n')
        self.assertEqual(self.run_profile(max_keys=2)['key']['duplicate_excess'], 1)
        with self.assertRaisesRegex(ValueError, 'key limit'):
            self.run_profile(max_keys=1)

    def test_duplicate_key_columns(self):
        self.write('company,year\nA,2025\n')
        with self.assertRaisesRegex(ValueError, 'Duplicate key'):
            profile(self.path, source_id='SYNTHETIC', release='v1', key=['company','company'])

    def test_existing_output_preserved(self):
        self.write('company,year\nA,2025\n')
        output = self.path.with_suffix('.json')
        output.write_text('existing')
        with self.assertRaises(FileExistsError):
            main([str(self.path), '--source-id', 'SYNTHETIC', '--release', 'v1', '--output', str(output)])
        self.assertEqual(output.read_text(), 'existing')

    def test_snapshot_survives_source_replacement(self):
        from unittest.mock import patch
        import profile_csv
        original = self.path.read_bytes() if self.path.exists() else b'company,year\nA,2025\n'
        self.path.write_bytes(original)
        wrapper = profile_csv.io.TextIOWrapper
        def replace_source(*args, **kwargs):
            self.write('company,year\nB,2025\nC,2025\n')
            return wrapper(*args, **kwargs)
        with patch.object(profile_csv.io, 'TextIOWrapper', side_effect=replace_source):
            result = self.run_profile(expected_sha256=hashlib.sha256(original).hexdigest())
        self.assertEqual(result['row_count'], 1)
        self.assertEqual(result['sha256'], hashlib.sha256(original).hexdigest())


if __name__ == '__main__':
    unittest.main()
