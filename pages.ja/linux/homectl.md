# homectl

> systemd-homed サービスを使ってホームディレクトリを作成、削除、変更、検査する。
> 詳細情報: <https://www.freedesktop.org/software/systemd/man/latest/homectl.html>。

- ユーザーアカウントとそれに関連するホームディレクトリを一覧表示する:

`homectl list`

- ユーザーアカウントとそれに関連するホームディレクトリを作成する:

`sudo homectl create {{username}}`

- 特定のユーザーとそれに関連するホームディレクトリを削除する:

`sudo homectl remove {{username}}`

- 特定のユーザーのパスワードを変更する:

`sudo homectl passwd {{username}}`

- 特定のホームディレクトリへのアクセスでシェルやコマンドを実行する:

`sudo homectl with {{username}} -- {{command}} {{command_arguments}}`

- 特定のホームディレクトリをロック/アンロックする:

`sudo homectl {{lock|unlock}} {{username}}`

- 特定のホームディレクトリに割り当てられたディスク容量を 100 GiB に変更する:

`sudo homectl resize {{username}} {{100G}}`

- ヘルプを表示する:

`homectl {{[-h|--help]}}`
