# caddy

> Go で書かれた、自動 HTTPS 付きのエンタープライズ対応オープンソース Web サーバー。
> 詳細情報: <https://caddyserver.com/docs/command-line>。

- Caddy をフォアグラウンドで開始する:

`caddy run`

- 指定した Caddyfile で Caddy を開始する:

`caddy run --config {{path/to/Caddyfile}}`

- Caddy をバックグラウンドで開始する:

`caddy start`

- バックグラウンドの Caddy プロセスを停止する:

`caddy stop`

- 指定したポートで、ブラウズ可能なインターフェース付きのシンプルなファイルサーバーを実行する:

`caddy file-server --listen :{{8000}} --browse`

- リバースプロキシサーバーを実行する:

`caddy reverse-proxy --from :{{80}} --to localhost:{{8000}}`
