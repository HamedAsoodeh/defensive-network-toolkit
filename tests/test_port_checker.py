import socket
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from port_checker import check_ports, is_private_or_loopback, validate_target


class TestTargetValidation(unittest.TestCase):
    def test_loopback_and_private_allowed(self):
        for host in ("127.0.0.1", "localhost", "192.168.1.10", "10.0.0.5"):
            self.assertTrue(is_private_or_loopback(host), host)
            validate_target(host)  # must not raise

    def test_public_ip_refused_by_default(self):
        self.assertFalse(is_private_or_loopback("203.0.113.10"))
        with self.assertRaises(ValueError):
            validate_target("203.0.113.10")

    def test_arbitrary_hostname_refused_by_default(self):
        with self.assertRaises(ValueError):
            validate_target("example.com")

    def test_invalid_port_rejected(self):
        with self.assertRaises(ValueError):
            check_ports("127.0.0.1", [70000])


class TestLiveCheck(unittest.TestCase):
    def test_open_and_closed_localhost_ports(self):
        listener = socket.socket()
        listener.bind(("127.0.0.1", 0))
        listener.listen(1)
        open_port = listener.getsockname()[1]
        try:
            results = {r.port: r.open for r in check_ports("127.0.0.1", [open_port, 9])}
        finally:
            listener.close()
        self.assertTrue(results[open_port])
        self.assertFalse(results[9])


if __name__ == "__main__":
    unittest.main()
