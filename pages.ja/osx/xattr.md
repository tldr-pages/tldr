# xattr

> ファイルシステムの拡張属性を扱うユーティリティ。
> 詳細情報: <https://keith.github.io/xcode-man-pages/xattr.1.html>。

- 指定したファイルのキー:値の拡張属性を一覧表示する:

`xattr -l {{file}}`

- 指定したファイルに属性を書き込む:

`xattr -w {{attribute_key}} {{attribute_value}} {{file}}`

- 指定したファイルから属性を削除する:

`xattr -d {{com.apple.quarantine}} {{file}}`

- 指定したファイルからすべての拡張属性を削除する:

`xattr -c {{file}}`

- 指定したディレクトリ内の属性を再帰的に削除する:

`xattr -rd {{attribute_key}} {{path/to/directory}}`
