# mcfly

> スマートなコマンド履歴検索・管理ツール。
> デフォルトのシェル履歴検索（`<Ctrl r>`）を、コマンドに文脈と関連性を与えるインテリジェントな検索エンジンに置き換える。
> 詳細情報: <https://github.com/cantino/mcfly>。

- 指定したシェル用の mcfly 連携コードを表示する:

`mcfly init {{bash|fish|zsh}}`

- 履歴からコマンドを検索する（結果20件）:

`mcfly search --results 20 "{{search_terms}}"`

- 新しいコマンドを履歴に追加する:

`mcfly add "{{command}}"`

- ディレクトリが移動したことを記録し、履歴レコードを古いパスから新しいパスへ移す:

`mcfly move "{{path/to/old_directory}}" "{{path/to/new_directory}}"`

- サジェストエンジンを訓練する（開発者用ツール）:

`mcfly train`

- 特定のサブコマンドのヘルプを表示する:

`mcfly help {{subcommand}}`
