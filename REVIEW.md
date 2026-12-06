# Security Review — flaws in a naive version, and how this code fixes them

Written as the review a hostile reviewer would give a typical first-draft
"network toolkit", and the concrete fix present in this repository.

## 1. Unsafe scanning defaults (scans the whole internet by accident)
**Naive flaw:** A port scanner that defaults to a user-supplied host, sweeps
all 65,535 ports, and happily targets public IPs invites misuse and
accidental unauthorised scanning.
**Fix here:** `port_checker.py` defaults to `127.0.0.1` and a 3-port list.
`validate_target()` only auto-allows loopback/private/link-local addresses
(via `ipaddress`); any other target — including arbitrary hostnames — is
refused unless the operator passes **both** `--allow-external` and
`--i-am-authorised`. A unit test asserts public IPs and hostnames are
refused by default.

## 2. Firewall tool that applies rules for you
**Naive flaw:** A generator that shells out to `iptables` can lock an
operator out of a remote machine, apply unreviewed rules, and becomes a
privilege-escalation toy if its inputs are attacker-influenced.
**Fix here:** `firewall_generator.py` only returns text. There is no
`subprocess`, `os.system`, or `Popen` anywhere in the file — and a unit
test reads the source and fails if any of those ever appear. Ports and
CIDRs are validated (`1–65535`, `ipaddress.ip_network`) before they can
reach the output, so config values cannot inject extra rule lines.

## 3. Log analyser that trusts log content / crashes on real logs
**Naive flaw:** Naive parsers use loose substring matching (counting
*successful* logins as failures), crash on malformed lines, or build shell
commands from log IPs (letting a crafted log line execute commands).
**Fix here:** Parsing uses anchored regexes that match only genuine
`Failed password ... from <ip>` and UFW `SRC=<ip> ... DPT=` events;
successful logins are ignored (tested). Files are read with
`errors="replace"` so one corrupt line cannot crash the run, results are
pure data (`Counter` aggregation), and nothing from the log is ever passed
to a shell or a network call. Threshold is validated (`>= 1`).

## 4. No authorisation framing
**Naive flaw:** Security tooling published without any scope statement
signals the author does not understand the legal/ethical boundary of the
work.
**Fix here:** The README leads with an authorised-use warning, the CLI
prints the warning on every run, and the checker's confirmation flag is
named `--i-am-authorised` so intent is explicit in shell history and
scripts.
