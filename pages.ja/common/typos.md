# typos

> ソースコード内のスペルミスを見つけて修正する。
> 詳細情報: <https://github.com/crate-ci/typos/blob/master/docs/reference.md>。

- ファイルまたはディレクトリのスペルミスをチェックする:

`typos {{path/to/file_or_directory}}`

- ファイルまたはディレクトリのタイプミスを自動で修正する:

`typos {{[-w|--write-changes]}} {{path/to/file_or_directory}}`

- 適用前に変更をプレビューする:

`typos --diff {{path/to/file_or_directory}}`

- 隠しファイルと隠しディレクトリを含めてファイルまたはディレクトリをチェックする:

`typos --hidden {{path/to/file_or_directory}}`

- 特定の `glob` パターンに一致するファイルを無視してファイルまたはディレクトリをチェックする:

`typos --exclude {{pattern}} {{path/to/file_or_directory}}`

- 現在の設定を特定のファイルに書き出す:

`typos --dump-config {{path/to/typos.toml}}`

- サポートされるすべてのファイルタイプを一覧表示する:

`typos --type-list`

- 特定の出力形式でスペルミスを表示する（デフォルトは `long`）:

`typos --format {{brief|long|json|...}} {{path/to/file_or_directory}}`
