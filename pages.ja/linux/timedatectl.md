# timedatectl

> システムの時刻と日付を制御する。
> 詳細情報: <https://www.freedesktop.org/software/systemd/man/latest/timedatectl.html>。

- 現在のシステムクロックの時刻を確認する:

`timedatectl`

- システムクロックのローカル時刻を直接設定する:

`timedatectl set-time "{{yyyy-MM-dd hh:mm:ss}}"`

- 利用可能なタイムゾーンを一覧表示する:

`timedatectl list-timezones`

- システムのタイムゾーンを設定する:

`timedatectl set-timezone {{timezone}}`

- ネットワーク時刻プロトコル（NTP）同期を有効にする:

`timedatectl set-ntp on`

- 時刻同期に関する情報を表示する（`systemd-timesyncd` 使用時のみ利用可能）:

`timedatectl timesync-status`

- ハードウェアクロックの時刻標準をローカルタイムに変更する:

`timedatectl set-local-rtc 1`
