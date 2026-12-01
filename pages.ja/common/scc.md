# scc

> コードの行数を数える。Go で書かれている。
> 詳細情報: <https://github.com/boyter/scc#usage>。

- 現在のディレクトリのコード行数を表示する:

`scc`

- 対象ディレクトリのコード行数を表示する:

`scc {{path/to/directory}}`

- すべてのファイルについて出力を表示する:

`scc --by-file`

- 特定の出力形式で出力を表示する（デフォルトは `tabular`）:

`scc {{[-f|--format]}} {{tabular|wide|json|csv|cloc-yaml|html|html-table}}`

- 特定のファイル拡張子を持つファイルだけを数える:

`scc {{[-i|--include-ext]}} {{go,java,js}}`

- ディレクトリをカウントから除外する:

`scc --exclude-dir {{.git,.hg}}`

- 出力を表示し、列で並べ替える（デフォルトはファイル順）:

`scc {{[-s|--sort]}} {{files|name|lines|blanks|code|comments|complexity}}`

- ヘルプを表示する:

`scc {{[-h|--help]}}`
