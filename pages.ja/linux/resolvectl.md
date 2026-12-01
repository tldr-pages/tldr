# resolvectl

> ドメイン名、IPv4・IPv6 アドレス、DNS リソースレコード、サービスを解決する。
> 注記: `systemd-resolved.service` が実行中である必要がある。
> 参照: `dig`, `nslookup`, `host`。
> 詳細情報: <https://www.freedesktop.org/software/systemd/man/latest/resolvectl.html>。

- DNS 設定を表示する:

`resolvectl`

- 1つ以上のドメインの IPv4・IPv6 アドレスを解決する:

`resolvectl query {{domain1 domain2 ...}}`

- 指定した IP アドレスのドメインを取得する:

`resolvectl query {{ip_address}}`

- ローカルの DNS キャッシュをすべてフラッシュする:

`resolvectl flush-caches`

- DNS 統計（トランザクション、キャッシュ、DNSSEC の判定）を表示する:

`resolvectl statistics`

- ドメインの MX レコードを取得する:

`resolvectl --legend {{no}} {{[-t|--type]}} MX query {{domain}}`

- SRV レコードを解決する。例えば `_xmpp-server._tcp gmail.com`:

`resolvectl service _{{service}}._{{protocol}} {{name}}`

- TLS キーを取得する:

`resolvectl tlsa tcp {{domain}}:443`
