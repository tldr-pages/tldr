# doggo

> 人間のための DNS クライアント。
> Golang で書かれている。
> 詳細情報: <https://github.com/mr-karan/doggo/blob/main/docs/src/content/docs/guide/reference.md>。

- シンプルな DNS ルックアップを実行する:

`doggo {{example.com}}`

- 特定のネームサーバーを使って MX レコードを問い合わせる:

`doggo MX {{codeberg.org}} @{{1.1.1.2}}`

- DNS over HTTPS を使う:

`doggo {{example.com}} @{{https://dns.quad9.net/dns-query}}`

- JSON 形式で出力する:

`doggo {{example.com}} {{[-J|--json]}} | jq '{{.responses[0].answers[].address}}'`

- 逆引き DNS ルックアップを実行する:

`doggo {{[-x|--reverse]}} {{8.8.4.4}} --short`
