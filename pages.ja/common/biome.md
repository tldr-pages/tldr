# biome

> Web プロジェクトのコードのフォーマット、リント、および品質チェックを行うツールチェーン。
> 詳細情報: <https://biomejs.dev/reference/cli/>。

- カレントディレクトリで Biome の設定ファイルを初期化:

`biome init`

- ファイルをフォーマットし、その場で上書きする:

`biome format --write {{path/to/file_or_directory}}`

- 変更を加えずにフォーマットをチェックする:

`biome format {{path/to/file_or_directory}}`

- ファイルをリントし、安全な修正を適用する:

`biome lint --write {{path/to/file_or_directory}}`

- フォーマット、リントおよびインポートの並び替えを行い、安全な修正を適用する:

`biome check --write {{path/to/file_or_directory}}`

- CIモードで全てのチェックを行う (修正を適用せず、問題が見つかった場合はエラーで終了する):

`biome ci {{path/to/file_or_directory}}`

- 特定のリントルールについて説明する:

`biome explain {{rule_name}}`

- バージョンを出力する:

`biome {{[-V|--version]}}`
