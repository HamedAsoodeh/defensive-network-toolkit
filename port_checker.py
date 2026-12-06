#!/usr/bin/env python3
"""Own-network port checker — defensive use only.

Checks TCP ports on hosts you own or are explicitly authorised to test.
Defaults to localhost. Non-private targets are refused unless the caller
passes --i-am-authorised AND --allow-external together.

Stdlib only. No banner grabbing, no exploitation, no evasion.
"""
import argparse
import ipaddress
import socket
import sys
from dataclasses import dataclass


@dataclass
class PortResult:
    host: str
    port: int
    open: bool


def is_private_or_loopback(host: str) -> bool:
    """True only for loopback / private / link-local addresses or 'localhost'."""
    if host in ("localhost",):
        return True
    try:
        ip = ipaddress.ip_address(host)
    except ValueError:
        return False  # hostnames other than localhost are not auto-trusted
    # Note: ip.is_private also matches documentation ranges (203.0.113.0/24),
    # so check the actual loopback / RFC1918 / link-local ranges explicitly.
    rfc1918 = (ipaddress.ip_network("10.0.0.0/8"),
               ipaddress.ip_network("172.16.0.0/12"),
               ipaddress.ip_network("192.168.0.0/16"))
    return ip.is_loopback or ip.is_link_local or any(ip in net for net in rfc1918)


def validate_target(host: str, allow_external: bool = False) -> None:
    if is_private_or_loopback(host):
        return
    if not allow_external:
        raise ValueError(
            f"Refusing to check non-private target {host!r}. "
            "Only scan systems you own or are authorised to test. "
            "For an authorised external target, pass --allow-external "
            "together with --i-am-authorised."
        )


def check_port(host: str, port: int, timeout: float = 1.0) -> PortResult:
    if not (1 <= port <= 65535):
        raise ValueError(f"Invalid port: {port}")
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.settimeout(timeout)
        open_ = sock.connect_ex((host, port)) == 0
    return PortResult(host=host, port=port, open=open_)


def check_ports(host, ports, timeout=1.0, allow_external=False):
    validate_target(host, allow_external=allow_external)
    return [check_port(host, p, timeout=timeout) for p in ports]


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--host", default="127.0.0.1", help="Default: 127.0.0.1 (localhost)")
    p.add_argument("--ports", default="22,80,443", help="Comma-separated ports")
    p.add_argument("--timeout", type=float, default=1.0)
    p.add_argument("--allow-external", action="store_true")
    p.add_argument("--i-am-authorised", action="store_true",
                   help="Confirm you own this target or have written authorisation to test it")
    args = p.parse_args(argv)
    if args.allow_external and not args.i_am_authorised:
        print("ERROR: --allow-external requires --i-am-authorised", file=sys.stderr)
        return 2
    try:
        ports = [int(x) for x in args.ports.split(",") if x.strip()]
        results = check_ports(args.host, ports, timeout=args.timeout,
                              allow_external=args.allow_external)
    except ValueError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    print("WARNING: Only check systems you own or are authorised to test.")
    for r in results:
        print(f"{r.host}:{r.port} {'OPEN' if r.open else 'closed/filtered'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
