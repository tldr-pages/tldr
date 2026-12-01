# duf

> Disk Usage/Free Utility。
> 参照: `ncdu`, `df`。
> 詳細情報: <https://github.com/muesli/duf#usage>。

- アクセス可能なデバイスを一覧表示する:

`duf`

- すべてを一覧表示する（疑似、重複、アクセス不可のファイルシステムなど）:

`duf --all`

- 指定したデバイスまたはマウントポイントのみを表示する:

`duf {{path/to/directory1 path/to/directory2 ...}}`

- 指定した基準で出力をソートする:

`duf --sort {{size|used|avail|usage}}`

- 特定のファイルシステムを表示または非表示にする:

`duf --{{only-fs|hide-fs}} {{tmpfs|vfat|ext4|xfs}}`

- キーで出力をソートする:

`duf --sort {{mountpoint|size|used|avail|usage|inodes|inodes_used|inodes_avail|inodes_usage|type|filesystem}}`

- テーマを変更する（`duf` が正しいテーマを使えない場合）:

`duf --theme {{dark|light}}`
