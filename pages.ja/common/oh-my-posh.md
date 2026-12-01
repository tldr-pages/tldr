# oh-my-posh

> あらゆるシェルのためのクロスプラットフォームなプロンプトエンジン。
> 詳細情報: <https://ohmyposh.dev/docs/installation/customize>。

- 現在のシェル名を表示する:

`oh-my-posh get shell`

- Bash 用に初期化する:

`eval "$(oh-my-posh init bash --config {{path/to/theme}})"`

- PowerShell 用に初期化する:

`oh-my-posh init pwsh --config {{path/to/theme}} | Invoke-Expression`

- Zsh 用に初期化する:

`eval "$(oh-my-posh init zsh --config {{path/to/theme}})"`

- ライブリロードを有効にする:

`oh-my-posh enable reload`

- ライブリロードを無効にする:

`oh-my-posh disable reload`

- トラブルシューティング用のデバッグ情報を表示する:

`oh-my-posh debug`

- 最新バージョンに更新する:

`oh-my-posh upgrade`
