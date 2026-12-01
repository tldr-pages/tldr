# whatwaf

> Web アプリケーションファイアウォールと保護システムを検出し、回避する。
> 詳細情報: <https://github.com/Ekultek/WhatWaf#basic-help-menu>。

- 単一の URL の保護を検出する。任意で詳細出力を使う:

`whatwaf {{[-u|--url]}} {{https://example.com}} --verbose`

- ファイル内の URL リスト（1行に1 URL）の保護を並行して検出する:

`whatwaf {{[-t|--threads]}} {{number}} {{[-l|--list]}} {{path/to/file}}`

- プロキシ経由でリクエストを送り、ファイルからカスタムのペイロードリストを使う（1行に1ペイロード）:

`whatwaf --proxy {{http://127.0.0.1:8080}} --pl {{path/to/file}} {{[-u|--url]}} {{https://example.com}}`

- Tor 経由でリクエストを送り、カスタムペイロードを使う（カンマ区切り。Tor がインストールされている必要がある）:

`whatwaf --tor {{[-p|--payloads]}} '{{payload1,payload2,...}}' {{[-u|--url]}} {{https://example.com}}`

- ランダムなユーザーエージェントを使い、スロットリングとタイムアウトを設定し、POST リクエストを送り、HTTPS 接続を強制する:

`whatwaf --ra --throttle {{seconds}} --timeout {{seconds}} {{[-P|--post]}} --force-ssl {{[-u|--url]}} {{http://example.com}}`

- 検出できるすべての WAF を一覧表示する:

`whatwaf --wafs`

- 利用可能なすべての改ざん（tamper）スクリプトを一覧表示する:

`whatwaf --tampers`
