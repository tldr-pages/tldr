# pkg_add

> OpenBSD でパッケージをインストール/更新する。
> 参照: `pkg_info`, `pkg_delete`。
> 詳細情報: <https://man.openbsd.org/pkg_add>。

- 依存関係を含め、すべてのパッケージを更新する:

`pkg_add -u`

- 新しいパッケージをインストールする:

`pkg_add {{package}}`

- `pkg_info` の生の出力からパッケージをインストールする:

`pkg_add -l {{path/to/file}}`
