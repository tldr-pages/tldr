# mtr

> Matt's Traceroute: traceroute と ping を組み合わせたツール。
> 参照: `traceroute`, `ping`。
> 詳細情報: <https://manned.org/mtr>。

- ホストへの traceroute を行い、すべての中間ホップに継続的に ping する:

`mtr {{example.com}}`

- IP アドレスとホスト名のマッピングを無効にする:

`mtr {{[-n|--no-dns]}} {{example.com}}`

- 各ホップに10回 ping した後に出力を生成する:

`mtr {{[-w|--report-wide]}} {{example.com}}`

- IPv4 または IPv6 を強制する:

`mtr -4 {{example.com}}`

- 同じホップへ別のパケットを送る前に、指定した時間（秒）待つ:

`mtr {{[-i|--interval]}} {{10}} {{example.com}}`

- 各ホップの自律システム番号（ASN）を表示する:

`mtr {{[-z|--aslookup]}} {{example.com}}`

- IP アドレスと逆引き DNS 名の両方を表示する:

`mtr {{[-b|--show-ips]}} {{example.com}}`
