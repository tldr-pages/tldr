# atuin

> シェルの履歴を検索可能なデータベースに保存する。
> 暗号化した履歴をマシン間で同期することもできる。
> 詳細情報: <https://docs.atuin.sh/>。

- 使用中のシェルに atuin を導入する:

`eval "$(atuin init {{bash|zsh|fish}})"`

- シェルのデフォルトの履歴ファイルから履歴を取り込む:

`atuin import auto`

- 特定のコマンドをシェルの履歴から検索する:

`atuin search {{コマンド}}`

- 指定したユーザー名、メールアドレス、パスワードで、デフォルトの同期サーバーにアカウントを登録する:

`atuin register {{[-u|--username]}} {{ユーザー名}} {{[-e|--email]}} {{メールアドレス}} {{[-p|--password]}} {{パスワード}}`

- デフォルトの同期サーバーにログインする:

`atuin login {{[-u|--username]}} {{ユーザー名}} {{[-p|--password]}} {{パスワード}}`

- 同期サーバーと履歴を同期する:

`atuin sync`
