# zstd

> Zstandard 圧縮でファイルを圧縮または解凍する。
> 詳細情報: <https://manned.org/zstd>。

- ファイルを `.zst` サフィックスの新しいファイルに圧縮する:

`zstd {{path/to/file}}`

- ファイルを解凍する:

`zstd {{[-d|--decompress]}} {{path/to/file.zst}}`

- `stdout` に解凍する:

`zstd {{[-d|--decompress]}} {{[-c|--stdout]}} {{path/to/file.zst}}`

- 圧縮レベルを指定してファイルを圧縮する。1=最速、19=最遅、3=デフォルト:

`zstd -{{1..19}} {{path/to/file}}`

- 超高速の圧縮レベルでファイルを圧縮する。1=デフォルト:

`zstd --fast={{1..131072}} {{path/to/file}}`

- より多くのメモリを使って、より高い圧縮レベル（最大22）をアンロックする（圧縮と解凍の両方）:

`zstd --ultra -{{1..22}} {{path/to/file}}`

- ワーキングスレッド数を物理 CPU コア数に設定する:

`zstd {{[-T|--threads]}} 0`
