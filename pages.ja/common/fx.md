# fx

> JSONを表示・処理する。
> 詳細情報: <https://fx.wtf/getting-started>。

- JSONファイルをインタラクティブに表示する:

`fx {{path/to/file.json}}`

- `stdin` からのJSONを整形・色付けして表示する:

`cat {{path/to/file.json}} | fx`

- URLからJSONデータを開く:

`curl {{url}} | fx`

- JavaScript風の式でJSONをフィルタリングする:

`fx {{path/to/file.json}} {{.name}}`

- TOML入力ファイルをJSONに変換する:

`fx --toml {{path/to/file.toml}}`

- YAML入力ファイルをJSONに変換する:

`fx --yaml {{path/to/file.yaml}}`
