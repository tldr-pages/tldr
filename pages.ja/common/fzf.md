# fzf

> あいまい検索ツール。
> 参照: `sk`。
> 詳細情報: <https://github.com/junegunn/fzf#usage>。

- 指定したディレクトリ内のすべてのファイルを対象に `fzf` を起動する:

`find {{ディレクトリ/サブディレクトリ}} -type f | fzf`

- 実行中のプロセスを対象に `fzf` を起動する:

`ps aux | fzf`

- `<Shift Tab>` で複数のファイルを選択し、ファイルに書き出す:

`find {{ディレクトリ/サブディレクトリ}} -type f | fzf {{[-m|--multi]}} >{{ディレクトリ/サブディレクトリ/ファイル}}`

- 指定したクエリで `fzf` を起動する:

`fzf {{[-q|--query]}} "{{クエリ}}"`

- `core` で始まり、`go`、`rb`、`py` のいずれかで終わる項目を対象に `fzf` を起動する:

`fzf {{[-q|--query]}} "^core go$ | rb$ | py$"`

- `pyc` に一致せず、`travis` を含む項目を対象に `fzf` を起動する:

`fzf {{[-q|--query]}} '!pyc travis'`
