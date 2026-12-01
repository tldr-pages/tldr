# jj

> バージョン管理システム Jujutsu。
> `log`、`describe`、`new`、`git` などの一部のサブコマンドには、独自の使用ドキュメントがあります。
> 詳細情報: <https://docs.jj-vcs.dev/latest/cli-reference/>。

- 指定したリビジョンセット（例：`B::D`、`A..D`、`B|C|D` など）のリビジョンの説明を更新する:

`jj {{[desc|describe]}} {{[-m|--message]}} "{{message}}" {{[-r|--revision]}} {{revsets}}`

- 指定したリビジョンの上に新しいコミット/リビジョンを作成する:

`jj new {{revset}}`

- 複数のリビジョンの上に新しいマージコミットを作成する:

`jj new {{revset1 revset2 ...}}`

- 作業コピーを特定のリビジョンに向け直す:

`jj edit {{revset}}`

- 前のコマンドを取り消す（それ自体が `undo` の場合もある）:

`jj undo`

- 作業コピーのスナップショットを取らずに jj サブコマンドを実行する:

`jj --ignore-working-copy {{subcommand}}`

- 特定のオペレーション時点で jj サブコマンドを実行する:

`jj {{[--at-op|--at-operation]}} {{operation}} {{subcommand}}`

- 特定のサブコマンド（`new`、`commit`、`desc` など）のヘルプを表示する:

`jj help {{subcommand}}`
