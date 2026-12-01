# gitui

> Git 用の軽量なキーボード専用 TUI。
> 参照： `tig`、`git-gui`。
> 詳細情報： <https://github.com/gitui-org/gitui>.

- 現在のディレクトリのリポジトリで `gitui` を起動する：

`gitui`

- 設定ディレクトリから読み込むカラーテーマのファイル名を指定する（デフォルトは `theme.ron`）：

`gitui {{[-t|--theme]}} {{theme2.ron}}`

- ログ出力を特定のファイルに保存する：

`gitui --logfile {{path/to/file}}`

- 現在のディレクトリのリポジトリ内の特定のファイルを調べる：

`gitui {{[-f|--file]}} {{path/to/file}}`

- ティックベースの更新の代わりに、通知ベースのファイルシステムウォッチャーを使う：

`gitui --watcher`

- バグレポートを生成する：

`gitui --bugreport`

- 特定の Git ディレクトリを使う：

`gitui {{[-d|--directory]}} {{path/to/directory}}`

- 特定の作業ディレクトリを使う：

`gitui {{[-w|--workdir]}} {{path/to/directory}}`
