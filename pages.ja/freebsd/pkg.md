# pkg

> FreeBSD パッケージマネージャー。
> 詳細情報: <https://man.freebsd.org/cgi/man.cgi?query=pkg>。

- 新しいパッケージをインストールする:

`pkg install {{package}}`

- パッケージを削除する:

`pkg delete {{package}}`

- すべてのパッケージをアップグレードする:

`pkg upgrade`

- パッケージを検索する:

`pkg search {{keyword}}`

- インストール済みパッケージを一覧表示する:

`pkg info`

- 不要な依存関係を削除する:

`pkg autoremove`
