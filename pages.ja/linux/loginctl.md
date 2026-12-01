# loginctl

> systemd ログインマネージャーを管理する。
> 参照: `lslogins`。
> 詳細情報: <https://www.freedesktop.org/software/systemd/man/latest/loginctl.html>。

- 現在のすべてのセッションを表示する:

`loginctl`

- 特定のセッションのすべてのプロパティを表示する:

`loginctl show-session {{session_id}} {{[-a|--all]}}`

- 特定のユーザーのすべてのプロパティを表示する:

`loginctl show-user {{username}}`

- ユーザーの特定のプロパティを表示する:

`loginctl show-user {{username}} {{[-p|--property]}} {{property_name}}`

- リモートホストで `loginctl` 操作を実行する:

`loginctl list-users {{[-H|--host]}} {{hostname}}`

- ユーザーをすべてのセッションからログアウトさせる:

`loginctl terminate-user {{username}}`

- ヘルプを表示する:

`loginctl {{[-h|--help]}}`
