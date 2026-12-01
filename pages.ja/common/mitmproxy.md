# mitmproxy

> 対話型の中間者 HTTP プロキシ。
> 参照: `mitmweb`, `mitmdump`。
> 詳細情報: <https://docs.mitmproxy.org/stable/>。

- デフォルト設定で `mitmproxy` を開始する（ポート `8080` で待ち受ける）:

`mitmproxy`

- カスタムのアドレスとポートにバインドして `mitmproxy` を開始する:

`mitmproxy --listen-host {{ip_address}} {{[-p|--listen-port]}} {{port}}`

- トラフィックを処理するスクリプトを使って `mitmproxy` を開始する:

`mitmproxy {{[-s|--scripts]}} {{path/to/script.py}}`

- SSL/TLS マスターキー付きのログを外部プログラム（wireshark など）にエクスポートする:

`SSLKEYLOGFILE="{{path/to/file}}" mitmproxy`

- プロキシサーバーの動作モードを指定する（`regular` がデフォルト）:

`mitmproxy {{[-m|--mode]}} {{regular|transparent|socks5|...}}`

- コンソールのレイアウトを設定する:

`mitmproxy --console-layout {{horizontal|single|vertical}}`

- プロキシされた全トラフィックを後の分析のためにファイルに保存する:

`mitmproxy {{[-w|--save-stream-file]}} {{path/to/dump.mitm}}`

- 以前に保存した HTTP フローファイルを再生する:

`mitmproxy {{[-nr|--no-server --rfile]}} {{path/to/dump.mitm}}`
