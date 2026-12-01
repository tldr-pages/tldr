# hurl

> シンプルなプレーンテキスト形式で定義された HTTP リクエストを実行し、テストする。
> `curl` を基盤にしている。
> 詳細情報: <https://hurl.dev/docs/manual.html>。

- ファイルから HTTP リクエストを実行する:

`hurl {{path/to/file.hurl}}`

- 使用する変数を設定して HTTP リクエストを実行する:

`hurl --variable {{variable_name}}={{value}} {{path/to/file.hurl}}`

- ログやレポートで隠されるシークレットを使って HTTP リクエストを実行する:

`hurl --secret {{secret_name}}={{value}} {{path/to/file.hurl}}`

- ファイルから変数とシークレットを読み込んで HTTP リクエストを実行する:

`hurl --variables-file {{path/to/variables_file}} --secrets-file {{path/to/secrets_file}} {{path/to/file.hurl}}`

- ファイル内の特定の HTTP リクエスト（エントリー2から5）を実行する:

`hurl --from-entry 2 --to-entry 5 {{path/to/file.hurl}}`

- ファイルから HTTP リクエストをテストし、HTML でレポートを生成する:

`hurl --test --report-html {{path/to/output_directory}} {{path/to/file.hurl}}`
