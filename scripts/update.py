from pathlib import Path
import ipaddress
import re
import urllib.request

root = Path(__file__).resolve().parents[1]
required = {"telegram.org", "t.me", "telegram.me", "telegram.dog", "telegra.ph", "telesco.pe"}
allowed = required | {"cdn-telegram.org", "comments.app", "contest.com", "graph.org",
    "quiz.directory", "tdesktop.com", "telega.one", "telegram-cdn.org",
    "telegram.space", "tg.dev", "tx.me", "usercontent.dev"}
sources = {
    "v2fly": "https://raw.githubusercontent.com/v2fly/domain-list-community/master/data/telegram",
    "MetaCubeX": "https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta/geo/geosite/telegram.list",
}

def download(url):
    with urllib.request.urlopen(url, timeout=30) as response:
        raw = response.read(65537)
    if len(raw) > 65536:
        raise ValueError("Unexpected response size")
    return raw.decode("utf-8")

def parse_domains(data, manual=False):
    result = set()
    for line in data.splitlines():
        line = line.split("#", 1)[0].strip().lower()
        if not line:
            continue
        parts = line.split()
        if any(x in parts[1:] for x in ("@ads", "@telemetry")):
            continue
        domain = parts[0]
        for prefix in ("full:", "domain:", "+."):
            if domain.startswith(prefix):
                domain = domain[len(prefix):]
                break
        valid = len(domain) <= 253 and "." in domain and all(
            re.fullmatch(r"[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?", label)
            for label in domain.split("."))
        if not valid or not any(domain == base or domain.endswith("." + base) for base in allowed):
            if manual:
                raise ValueError(f"Unexpected manual domain: {domain}")
            print(f"Skipped: {domain}")
            continue
        result.add(domain)
    if not required.issubset(result) or not 6 <= len(result) <= 200:
        raise ValueError("Missing required domains or invalid count")
    return result

domains = parse_domains((root / "domains.txt").read_text(), manual=True)
for name, url in sources.items():
    entries = parse_domains(download(url))
    print(f"{name}: {len(entries)} accepted domains")
    domains.update(entries)
if len(domains) > 200:
    raise ValueError("Combined domain list too large")

nets = set()
for line in download("https://core.telegram.org/resources/cidr.txt").splitlines():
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

ipv4 = "".join(f"{n}\n" for n in sorted(nets))
for name, data in {"ipv4.txt": ipv4, "Telegram.mtrickle": "\n".join(sorted(domains)) + "\n" + ipv4}.items():
    target = root / name
    tmp = target.with_suffix(target.suffix + ".tmp")
    tmp.write_text(data, encoding="utf-8")
    tmp.replace(target)
print(f"Validated {len(domains)} domains and {len(nets)} IPv4 networks")
