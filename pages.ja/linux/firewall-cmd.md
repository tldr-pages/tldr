# firewall-cmd

> firewalld クライアント。
> ランタイムまたは永続的なファイアウォール設定の状態を表示し適応させる。
> 詳細情報: <https://firewalld.org/documentation/man-pages/firewall-cmd>。

- ランタイム設定の状態で、利用可能なすべてのファイアウォールゾーンとルールを表示する:

`firewall-cmd --list-all-zones`

- インターフェースを block ゾーンに永続的に移動し、すべての通信を事実上ブロックする:

`firewall-cmd --permanent --zone {{block}} --change-interface {{enp1s0}}`

- 指定したゾーンでサービスのポートを永続的に開く（`public` ゾーンでのポート443など）:

`firewall-cmd --permanent --zone {{public}} --add-service {{https}}`

- 指定したゾーンでサービスのポートを永続的に閉じる（`public` ゾーンでのポート80など）:

`firewall-cmd --permanent --zone {{public}} --remove-service {{http}}`

- 指定したゾーンで着信パケットのポートを永続的に転送する（`public` ゾーン入場時のポート443から8443へなど）:

`firewall-cmd --permanent --zone {{public}} --add-rich-rule 'rule family "{{ipv4|ipv6}}" forward-port port "{{443}}" protocol "{{udp|tcp}}" to-port "{{8443}}"'`

- firewalld をリロードし、ランタイムの変更を失わせて永続設定を即座に有効化する:

`firewall-cmd --reload`

- ランタイム設定の状態を永続設定に保存する:

`firewall-cmd --runtime-to-permanent`

- 緊急時にパニックモードを有効にする。すべてのトラフィックが破棄され、アクティブな接続は終了される:

`firewall-cmd --panic-on`
