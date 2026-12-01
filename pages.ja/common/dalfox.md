# dalfox

> 自動化に焦点を当てた強力なオープンソース XSS スキャナー。
> 詳細情報: <https://dalfox.hahwul.com/reference/cli/>。

- 単一の URL の XSS 脆弱性をスキャンする:

`dalfox url {{https://example.com}}`

- 認証用ヘッダーを使って URL をスキャンする:

`dalfox url {{https://example.com}} {{[-H|--header]}} '{{X-My-Header: 123}}'`

- ファイルから URL のリストをスキャンする:

`dalfox file {{path/to/file}}`

- Dalfox を REST API サーバーとして開始する:

`dalfox server --host {{0.0.0.0}} --port {{8080}}`
