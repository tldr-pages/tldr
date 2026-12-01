# ouch

> ファイルやディレクトリを圧縮・解凍するユーティリティ。
> 詳細情報: <https://crates.io/crates/ouch>。

- 特定のファイルを解凍する:

`ouch decompress {{path/to/archive.tar.xz}}`

- ファイルを特定の場所に解凍する:

`ouch decompress {{path/to/archive.tar.xz}} --dir {{path/to/directory}}`

- 複数のファイルを解凍する:

`ouch decompress {{path/to/archive1.tar path/to/archive2.tar.gz ...}}`

- ファイルを圧縮する:

`ouch compress {{path/to/file1 path/to/file2 ...}} {{path/to/archive.zip}}`
