# networkctl

> ネットワークリンクの状態を照会する。
> `systemd-networkd` を使ってネットワーク設定を管理する。
> 詳細情報: <https://www.freedesktop.org/software/systemd/man/latest/networkctl.html>。

- 既存のリンクとその状態を一覧表示する:

`networkctl`

- ネットワーク全体の状態を表示する:

`networkctl status`

- ネットワークデバイスを起動する:

`sudo networkctl up {{interface1 interface2 ...}}`

- ネットワークデバイスを停止する:

`sudo networkctl down {{interface1 interface2 ...}}`

- 動的設定（DHCP サーバーから受け取った IP アドレスなど）を更新する:

`sudo networkctl renew {{interface1 interface2 ...}}`

- 設定ファイル（`.netdev` と `.network`）をリロードする:

`sudo networkctl reload`

- ネットワークインターフェースを再設定する（設定を編集した場合は、先に `networkctl reload` を呼ぶ必要がある）:

`sudo networkctl reconfigure {{interface1 interface2 ...}}`
