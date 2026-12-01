# starship

> あらゆるシェル向けの、最小限で超高速、無限にカスタマイズ可能なプロンプト。
> `init` などの一部のサブコマンドには、独自の使用方法ドキュメントがある。
> 詳細情報: <https://starship.rs/>。

- 指定したシェル用の starship 連携コードを表示する:

`starship init {{bash|elvish|fish|ion|powershell|tcsh|zsh|nu|xonsh|cmd}}`

- 現在のプロンプトの各部分を説明し、レンダリングにかかった時間を表示する:

`starship explain`

- 計算済みの starship 設定を表示する（代わりにデフォルト設定を表示するには `--default` を使う）:

`starship print-config`

- サポートされるモジュールを一覧表示する:

`starship module --list`

- デフォルトのエディタで starship 設定を編集する:

`starship config`

- システムと starship 設定の情報が事前入力されたバグ報告用 GitHub Issue を作成する:

`starship bug-report`

- 指定したシェル用の補完スクリプトを表示する:

`starship completions {{bash|elvish|fish|powershell|zsh}}`

- サブコマンドのヘルプを表示する:

`starship {{subcommand}} --help`
