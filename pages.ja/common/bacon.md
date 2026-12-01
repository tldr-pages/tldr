# bacon

> Rust のバックグラウンドコードチェッカー。
> 詳細情報: <https://github.com/Canop/bacon>。

- 現在のディレクトリで変更が検出されるたびに `cargo check` を実行する:

`bacon`

- 指定したディレクトリで変更が検出されるたびに `cargo test` を実行する:

`bacon test {{path/to/directory}}`

- 現在のディレクトリで変更が検出されるたびにすべてのターゲットに対して `cargo check` を実行する:

`bacon check-all`

- 現在のディレクトリで変更が検出されるたびに特定のジョブを実行する:

`bacon {{run|test|clippy|doc|...}}`

- 現在利用可能なすべてのジョブを一覧表示する:

`bacon --list-jobs`

- `bacon.toml` 設定ファイルを初期化する:

`bacon --init`
