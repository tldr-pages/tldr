# bandwhich

> プロセス、接続、またはリモート IP/ホスト名ごとの現在のネットワーク使用状況を表示する。
> 詳細情報: <https://github.com/imsnif/bandwhich#usage>。

- リモートアドレスの表のみを表示する:

`bandwhich {{[-a|--addresses]}}`

- DNS クエリを表示する:

`bandwhich {{[-s|--show-dns]}}`

- 合計（累積）の使用量を表示する:

`bandwhich {{[-t|--total-utilization]}}`

- 特定のネットワークインターフェースのネットワーク使用状況を表示する:

`bandwhich {{[-i|--interface]}} {{eth0}}`

- 指定した DNS サーバーで DNS クエリを表示する:

`bandwhich {{[-s|--show-dns]}} {{[-d|--dns-server]}} {{dns_server_ip}}`
