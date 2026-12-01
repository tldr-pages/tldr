# starship

> あらゆるシェルのための、最小限で超高速、無限にカスタマイズ可能なプロンプト。
> `init` などの一部のサブコマンドには独自の使用ドキュメントがある。
> 詳細情報: <https://starship.rs/>。

- 指定したシェル用の starship 統合コードを表示する:

`starship init {{bash|elvish|fish|ion|powershell|tcsh|zsh|nu|xonsh|cmd}}`

- 現在のプロンプトの各部分を説明し、そのレンダリングにかかった時間を表示する:

`starship explain`

- 計算された starship 設定を表示する（代わりにデフォルト設定を表示するには `--default` を使う）:

`starship print-config`

- サポートされるモジュールを一覧表示する:

`starship module --list`

- デフォルトのエディタで starship 設定を編集する:

`starship config`

- システムと starship 設定に関する情報が事前入力されたバグ報告の GitHub Issue を作成する:

`starship bug-report`

- 指定したシェルの補完スクリプトを表示する:

`starship completions {{bash|elvish|fish|powershell|zsh}}`

- サブコマンドのヘルプを表示する:

`starship {{subcommand}} --help`
