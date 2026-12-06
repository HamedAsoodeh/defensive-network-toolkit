import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from log_analyzer import analyse_file, analyse_lines

SAMPLE = Path(__file__).resolve().parent.parent / "sample_data" / "sample_auth.log"


class TestLogAnalyzer(unittest.TestCase):
    def test_sample_flags_brute_force_source(self):
        findings = {f.ip: f for f in analyse_file(str(SAMPLE), threshold=5)}
        self.assertEqual(findings["203.0.113.45"].failed_logins, 6)
        self.assertTrue(findings["203.0.113.45"].flagged)

    def test_low_volume_source_not_flagged(self):
        findings = {f.ip: f for f in analyse_file(str(SAMPLE), threshold=5)}
        self.assertEqual(findings["192.168.1.55"].failed_logins, 1)
        self.assertFalse(findings["192.168.1.55"].flagged)

    def test_denied_connections_counted(self):
        findings = {f.ip: f for f in analyse_file(str(SAMPLE), threshold=5)}
        self.assertEqual(findings["198.51.100.23"].denied_connections, 2)

    def test_successful_logins_ignored_and_empty_input(self):
        self.assertEqual(analyse_lines(["Accepted password for a from 10.0.0.1 port 1 ssh2"]), [])
        self.assertEqual(analyse_lines([]), [])

    def test_invalid_threshold(self):
        with self.assertRaises(ValueError):
            analyse_lines([], threshold=0)


if __name__ == "__main__":
    unittest.main()
