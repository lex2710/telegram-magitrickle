# Sources and scope

This repository publishes plain-text MagiTrickle subscriptions. MagiTrickle's parser detects newline-separated domain and subnet rules automatically.

## Telegram

- Domains: https://github.com/v2fly/domain-list-community/blob/master/data/telegram
- IP prefixes: https://core.telegram.org/resources/cidr.txt
- Feed: https://raw.githubusercontent.com/lex2710/telegram-magitrickle/main/Telegram.mtrickle
- Updated daily at 03:17 UTC.

## YouTube

- Domains: https://github.com/itdoginfo/allow-domains/blob/main/Services/youtube.lst
- Raw source: https://raw.githubusercontent.com/itdoginfo/allow-domains/main/Services/youtube.lst
- Feed: https://raw.githubusercontent.com/lex2710/telegram-magitrickle/main/YouTube.mtrickle
- Updated daily at 03:29 UTC.

## Important limitations

- The YouTube feed is domain-only. There is no narrow, official, stable YouTube-only CIDR feed used here.
- Google publishes broad IP ranges that cover many Google services, not just YouTube. Adding those ranges could route unrelated Google traffic through the VPN, so this repository intentionally does not include them.
- YouTube video delivery uses Google infrastructure and hostnames can change. The community-maintained domain source is not guaranteed to cover every YouTube feature, embedded player, upload, advertisement, or future endpoint.
- DNS-derived routing may not catch connections made directly to IP addresses. Test playback, search, login, and apps on your network after enabling the subscription.
- A domain list is not a guarantee that YouTube will work in every network or ISP environment.
