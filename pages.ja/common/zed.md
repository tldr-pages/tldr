# zed

> 高速、効率的、便利に設計されたテキストエディタ。
> 詳細情報: <https://zed.dev/docs/reference/cli>。

- Zed で特定のパスを開く:

`zed {{path/to/file_or_directory1 path/to/file_or_directory2 ...}}`

- パスをフォアグラウンドで開き、ログを表示する:

`zed {{path/to/project}} --foreground`

- パスを新しいウィンドウで開く:

`zed {{path/to/project}} {{[-n|--new]}}`

- 指定した行番号と列でファイルを開く:

`zed {{path/to/file}}:{{line_number}}:{{column_number}}`

- ファイルの2つのバージョンの差分タブを Zed で開く:

`zed --diff {{path/to/old_file}} {{path/to/new_file}}`
