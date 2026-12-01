# atool

> さまざまな種類のファイルアーカイブを管理するスクリプト。
> `atool` は外部のアーカイバプログラムを使うが、アーカイブの一覧表示、展開、作成、管理のための一貫したコマンドラインインターフェースを提供する。
> 詳細情報: <https://manned.org/atool>。

- アーカイブ内のファイルを一覧表示する:

`atool {{[-l|--list]}} {{path/to/archive.zip}}`

- アーカイブを展開する（必要に応じて安全にサブディレクトリを作成する）:

`atool {{[-x|--extract]}} {{archive.tar.gz}}`

- アーカイブを特定のディレクトリに展開する:

`atool {{[-X|--extract-to]}} {{path/to/output_directory}} {{archive.rar}}`

- アーカイブ内の特定のファイルの内容を `stdout` に表示する（`cat` のような）:

`atool {{[-c|--cat]}} {{archive.tar}} {{path/to/file_in_archive.txt}}`

- 指定したファイルやディレクトリから新しいアーカイブを作成する:

`atool {{[-a|--add]}} {{new_archive.zip}} {{path/to/file1 path/to/file2 ...}}`

- アーカイブ内のファイルを一覧表示し、出力をページャに送る:

`atool {{[-l|--list]}} {{[-p|--page]}} {{large_archive.tar.bz2}}`

- 複数のアーカイブを一度に展開する（必要に応じてそれぞれ独自のサブディレクトリへ）:

`atool {{[-x|--extract]}} {{[-e|--each]}} {{archive1.zip}} {{archive2.tar.gz}} {{*.rar}}`

- アーカイブをある形式から別の形式に再パックする（例: `.tar.gz` から `.tar.7z` へ）:

`atool {{[-r|--repack]}} {{old_archive.tar.gz}} {{new_archive.tar.7z}}`
