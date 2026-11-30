# starship

> あらゆるシェルで使える、最小で爆速、無限にカスタマイズ可能なプロンプト。
> `init` などの一部のサブコマンドには、独自のドキュメントがある。
> 詳細情報: <https://starship.rs/>。

- 指定したシェルの starship 連携コードを表示する:

`starship init {{bash|elvish|fish|ion|powershell|tcsh|zsh|nu|xonsh|cmd}}`

- 現在のプロンプトの各部分を説明し、描画にかかった時間を表示する:

`starship explain`

- 計算済みの starship 設定を表示する (`--default` を使うとデフォルト設定を表示する):

`starship print-config`

- サポートされているモジュールを一覧表示する:

`starship module --list`

- デフォルトのエディタで starship の設定を編集する:

`starship config`

- システムと starship 設定の情報をあらかじめ入れたバグ報告用の GitHub issue を作成する:

`starship bug-report`

- 指定したシェルの補完スクリプトを表示する:

`starship completions {{bash|elvish|fish|powershell|zsh}}`

- サブコマンドのヘルプを表示する:

`starship {{subcommand}} --help`
