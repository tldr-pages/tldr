# diskutil

> ローカルディスクとボリュームを管理するユーティリティ。
> `partitiondisk` などの一部のサブコマンドには、独自の使用ドキュメントがある。
> 詳細情報: <https://keith.github.io/xcode-man-pages/diskutil.8.html>。

- 現在利用可能なすべてのディスク、パーティション、マウント済みボリュームを一覧表示する:

`diskutil list`

- ボリュームのファイルシステムデータ構造を修復する:

`diskutil repairVolume {{/dev/disk}}`

- ボリュームをアンマウントする:

`diskutil unmountDisk {{/dev/disk}}`

- CD/DVD を取り出す（先にアンマウントする）:

`diskutil eject {{/dev/diskX}}`
