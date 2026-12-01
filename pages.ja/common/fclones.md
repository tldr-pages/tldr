# fclones

> 効率的な重複ファイルの検索と削除。
> 詳細情報: <https://github.com/pkolaczk/fclones#usage>。

- 現在のディレクトリで重複ファイルを検索する:

`fclones group .`

- 複数のディレクトリで重複ファイルを検索し、結果をキャッシュする:

`fclones group --cache {{path/to/directory1 path/to/directory2 ...}}`

- 指定したディレクトリのみで重複ファイルを検索し、サブディレクトリをスキップして、結果をファイルに保存する:

`fclones group {{path/to/directory}} --depth 1 >{{path/to/file.txt}}`

- TXT ファイル内の重複ファイルを別のディレクトリに移動する:

`fclones <{{path/to/file.txt}} move {{path/to/target_directory}}`

- 実際にリンクせずに、TXT ファイル内のソフトリンクをシミュレートする:

`fclones <{{path/to/file.txt}} link --soft --dry-run 2 >/dev/null`

- ファイルに保存せずに、現在のディレクトリから最も新しい重複を削除する:

`fclones group . | fclones remove --priority newest`

- 外部コマンドを使って EXIF データを取り除いてから重複マッチングを行うことで、現在のディレクトリの JPEG ファイルを前処理する:

`fclones group . --name '*.jpg' -i --transform 'exiv2 -d a $IN' --in-place`
