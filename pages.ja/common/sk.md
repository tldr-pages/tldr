# sk

> Rust で書かれたあいまい検索ツール。
> 参照: `fzf`。
> 詳細情報: <https://github.com/skim-rs/skim>。

- 指定したディレクトリ内のすべてのファイルで `skim` を開始する:

`find {{path/to/directory}} -type f | sk`

- 実行中のプロセスで `skim` を開始する:

`ps aux | sk`

- 指定したクエリで `skim` を開始する:

`sk --query "{{query}}"`

- `<Shift Tab>` で複数のファイルを選択し、ファイルに書き込む:

`find {{path/to/directory}} -type f | sk --multi >{{path/to/file}}`
