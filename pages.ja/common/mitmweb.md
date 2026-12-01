# mitmweb

> Web ベースの対話型中間者 HTTP プロキシ。
> 参照: `mitmproxy`。
> 詳細情報: <https://docs.mitmproxy.org/stable/concepts-options/>。

- デフォルト設定で `mitmweb` を開始する:

`mitmweb`

- カスタムのアドレスとポートにバインドして `mitmweb` を開始する:

`mitmweb --listen-host {{ip_address}} --listen-port {{port}}`

- スクリプトを使って `mitmweb` を開始する:

`mitmweb --scripts {{path/to/script.py}}`
