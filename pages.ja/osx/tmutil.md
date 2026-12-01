# tmutil

> Time Machine バックアップを管理するユーティリティ。
> 詳細情報: <https://keith.github.io/xcode-man-pages/tmutil.8.html>。

- HFS+ ドライブをバックアップ先に設定する:

`sudo tmutil setdestination {{path/to/disk_mount_point}}`

- APFS 共有または SMB 共有をバックアップ先に設定する:

`sudo tmutil setdestination "{{protocol://user:password@host/share}}"`

- 指定した保存先を保存先リストに追加する:

`sudo tmutil setdestination -a {{destination}}`

- 自動バックアップを有効にする:

`sudo tmutil enable`

- 自動バックアップを無効にする:

`sudo tmutil disable`

- バックアップが実行中でなければ開始し、シェルの制御を手放す:

`sudo tmutil startbackup`

- バックアップを開始し、完了するまでブロックする:

`sudo tmutil startbackup -b`

- バックアップを停止する:

`sudo tmutil stopbackup`
