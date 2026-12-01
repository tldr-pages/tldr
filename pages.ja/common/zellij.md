# zellij

> 全部入りのターミナルマルチプレクサー。
> 参照: `tmux`、`screen`、`herdr`。
> 詳細情報: <https://zellij.dev/documentation/>。

- 名前付きの新しいセッションを開始する:

`zellij {{[-s|--session]}} {{name}}`

- 既存のセッションを一覧表示する:

`zellij {{[ls|list-sessions]}}`

- 最も最近使ったセッションにアタッチする:

`zellij {{[a|attach]}}`

- 新しいペインを開く（zellij セッション内）:

`<Alt n>`

- 現在のセッションからデタッチする（zellij セッション内）:

`<Ctrl o><d>`
