# drill

> さまざまな DNS クエリを実行する。
> 詳細情報: <https://manned.org/drill>。

- ホスト名に関連付けられた IP を調べる（A レコード）:

`drill {{example.com}}`

- 指定したドメイン名に関連付けられたメールサーバーを調べる（MX レコード）:

`drill mx {{example.com}}`

- 指定したドメイン名のすべてのタイプのレコードを取得する:

`drill any {{example.com}}`

- クエリ先の代替 DNS サーバーを指定する:

`drill {{example.com}} @{{8.8.8.8}}`

- IP アドレスの逆引き DNS 参照を実行する（PTR レコード）:

`drill -x {{8.8.8.8}}`

- ルートサーバーからドメイン名まで DNSSEC トレースを実行する:

`drill -TD {{example.com}}`

- ドメイン名の DNSKEY レコードを表示する:

`drill -s dnskey {{example.com}}`
