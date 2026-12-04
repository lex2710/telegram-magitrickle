# Sources and scope

This repository publishes a MagiTrickle-compatible text subscription at `Telegram.mtrickle`.

The daily GitHub Actions workflow rebuilds it from:

- Domains: https://github.com/v2fly/domain-list-community/blob/master/data/telegram
- IP prefixes: https://core.telegram.org/resources/cidr.txt

MagiTrickle's subscription parser accepts newline-separated rules and detects domain, namespace, IPv4 subnet, and IPv6 subnet rule types. The feed is therefore a mixed domain + CIDR feed, not just a domain list.

## Important limitations

- The domain source is a community-maintained list; it can change independently of Telegram.
- Telegram's official CIDR resource is useful for Telegram-related network routing, but it should not be treated as a guarantee that every media CDN or every peer-to-peer call is covered.
- Telegram calls may use peer-to-peer paths, and shared CDN ranges can also carry unrelated traffic. This list intentionally does not add broad third-party CDN ranges.
- MagiTrickle routes domain-derived traffic after DNS observation; CIDR rules are what cover direct-IP Telegram connections.
- The workflow updates this repository daily at 03:17 UTC and can also be started manually from the Actions tab.

## Subscription URL

```
https://raw.githubusercontent.com/lex2710/telegram-magitrickle/main/Telegram.mtrickle
```

Set the subscription interval in MagiTrickle to 86400 seconds (24 hours), and select the AmneziaWG interface for the Telegram subscription.
