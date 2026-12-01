# coredumpctl

> 保存されたコアダンプとメタデータを取得し処理する。
> 詳細情報: <https://www.freedesktop.org/software/systemd/man/latest/coredumpctl.html>。

- キャプチャされたすべてのコアダンプを一覧表示する:

`coredumpctl`

- プログラムのキャプチャされたコアダンプを一覧表示する:

`coredumpctl list {{program_name}}`

- 特定のシグナルに基づいてコアダンプをフィルタリングする:

`coredumpctl list COREDUMP_SIGNAL={{1..64}}`

- PID を持つプログラムに一致するコアダンプに関する情報を表示する:

`coredumpctl info {{process_id}}`

- 最後のコアダンプを使ってデバッガを起動する:

`coredumpctl debug`

- プログラムの最後のコアダンプを使ってデバッガを起動する:

`coredumpctl debug {{program_name}}`

- プログラムの最後のコアダンプをファイルに抽出する:

`coredumpctl dump {{program_name}} {{[-o|--output]}} {{path/to/file}}`

- debuginfod とページネーションのプロンプトをスキップし、`gdb` 使用時にバックトレースを表示する:

`coredumpctl debug {{[-A|--debugger-arguments]}} "-iex 'set debuginfod enabled on' -iex 'set pagination off' -ex bt"`
