# fx

> JSON を表示し処理する。
> 詳細情報: <https://fx.wtf/getting-started>。

- JSON ファイルを対話的に表示する:

`fx {{path/to/file.json}}`

- `stdin` からの JSON を整形し色付けする:

`cat {{path/to/file.json}} | fx`

- URL から JSON データを開く:

`curl {{url}} | fx`

- JavaScript 風の式を使って JSON をフィルタリングする:

`fx {{path/to/file.json}} {{.name}}`

- TOML 入力ファイルを JSON にパースする:

`fx --toml {{path/to/file.toml}}`

- YAML 入力ファイルを JSON にパースする:

`fx --yaml {{path/to/file.yaml}}`
