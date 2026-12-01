# lazygit

> Gitコマンド用のシンプルなターミナルUI。リポジトリを管理するための直感的なインターフェースを提供する。
> 詳細情報: <https://manned.org/lazygit>。

- 現在のリポジトリでLazygitを開く:

`lazygit`

- 特定のGitリポジトリでLazygitを開く:

`lazygit {{[-p|--path]}} {{path/to/repository}}`

- 特定のパネルにフォーカスしてLazygitを起動する:

`lazygit {{status|branch|log|stash|...}}`

- Lazygitのデフォルト設定を表示する:

`lazygit {{[-c|--config]}}`

- Lazygitのログを追跡表示する（別のターミナルでデバッグモードを使う際に便利）:

`lazygit {{[-l|--logs]}}`

- デバッグモードでLazygitを実行する:

`lazygit {{[-d|--debug]}}`

- 設定ディレクトリを表示する:

`lazygit {{[-cd|--print-config-dir]}}`
