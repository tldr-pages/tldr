# peco

> 対話的フィルタリングツール。
> 詳細情報: <https://github.com/peco/peco#command-line-options>。

- 指定したディレクトリ内のすべてのファイルで `peco` を開始する:

`find {{path/to/directory}} -type f | peco`

- 実行中のプロセスで `peco` を開始する:

`ps aux | peco`

- 指定したクエリで `peco` を開始する:

`peco --query "{{query}}"`
