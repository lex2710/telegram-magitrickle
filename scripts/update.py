from pathlib import Path
import ipaddress
import urllib.request

root = Path(__file__).resolve().parents[1]
url = "https://core.telegram.org/resources/cidr.txt"
with urllib.request.urlopen(url, timeout=30) as response:
    raw = response.read(65537)
if len(raw) > 65536:
    raise ValueError("Unexpected response size")
nets = set()
for line in raw.decode("utf-8").splitlines():
    line = line.strip()
    if not line or line.startswith("#"):
        continue
    net = ipaddress.ip_network(line, strict=True)
    if net.version == 4:
        if not net.is_global or net.prefixlen < 16:
            raise ValueError(f"Unexpected network: {net}")
        nets.add(net)
if not 5 <= len(nets) <= 100 or sum(n.num_addresses for n in nets) > 65536:
    raise ValueError("Unexpected IPv4 list size")
domains = sorted(set(line.strip() for line in (root / "domains.txt").read_text().splitlines() if line.strip()))
if not domains or any(not all(c.isascii() and (c.isalnum() or c in ".-") for c in d) or "." not in d for d in domains):
    raise ValueError("Invalid domain list")
ipv4 = "".join(f"{n}\n" for n in sorted(nets))
(root / "ipv4.txt").write_text(ipv4)
(root / "Telegram.mtrickle").write_text("".join(d + "\n" for d in domains) + ipv4)
