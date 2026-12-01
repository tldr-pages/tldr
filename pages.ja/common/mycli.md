# mycli

> 自動補完とシンタックスハイライトができる、MySQL、MariaDB、Percona 用の CLI。
> 詳細情報: <https://manned.org/mycli>。

- 現在のユーザーのユーザー名を使い、ポート 3306 のローカルデータベースに接続する:

`mycli {{database_name}}`

- データベースに接続する（パスワードの入力を求められる）:

`mycli {{[-u|--user]}} {{username}} {{database_name}}`

- 別のホスト上のデータベースに接続する:

`mycli {{[-h|--host]}} {{database_host}} {{[-P|--port]}} {{port}} {{[-u|--user]}} {{username}} {{database_name}}`
