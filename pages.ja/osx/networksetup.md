# networksetup

> ネットワークシステム環境設定のための設定ツール。
> 詳細情報: <https://support.apple.com/guide/remote-desktop/about-networksetup-apdd0c5a2d5/mac>。

- 利用可能なネットワークサービスプロバイダ（Ethernet、Wi-Fi、Bluetooth など）を一覧表示する:

`networksetup -listallnetworkservices`

- 特定のネットワークデバイスのネットワーク設定を表示する:

`networksetup -getinfo "{{Wi-Fi}}"`

- 現在接続している Wi-Fi ネットワーク名を取得する（Wi-Fi デバイスは通常 en0 または en1）:

`networksetup -getairportnetwork {{en0}}`

- 特定の Wi-Fi ネットワークに接続する:

`networksetup -setairportnetwork {{en0}} {{ssid}} {{password}}`
