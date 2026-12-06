import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from firewall_generator import generate_iptables, generate_nftables


class TestIptables(unittest.TestCase):
    def test_default_drop_and_allowed_ports(self):
        out = generate_iptables([22, 443])
        self.assertIn(":INPUT DROP", out)
        self.assertIn("--dport 443", out)
        self.assertIn("ESTABLISHED,RELATED", out)
        self.assertTrue(out.rstrip().endswith("COMMIT"))

    def test_ssh_restricted_to_cidr(self):
        out = generate_iptables([22], allow_ssh_from="192.168.1.0/24")
        self.assertIn("-s 192.168.1.0/24 --dport 22", out)

    def test_invalid_port_and_cidr_rejected(self):
        with self.assertRaises(ValueError):
            generate_iptables([0])
        with self.assertRaises(ValueError):
            generate_iptables([22], allow_ssh_from="not-a-cidr")


class TestNftables(unittest.TestCase):
    def test_structure(self):
        out = generate_nftables([80, 443])
        self.assertIn("table inet filter", out)
        self.assertIn("policy drop", out)
        self.assertIn("tcp dport { 80, 443 }", out)

    def test_generator_never_applies_rules(self):
        src = (Path(__file__).resolve().parent.parent / "firewall_generator.py").read_text()
        for forbidden in ("import subprocess", "os.system(", "Popen("):
            self.assertNotIn(forbidden, src)


if __name__ == "__main__":
    unittest.main()
