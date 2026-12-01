# bluetoothctl

> Bluetooth デバイスを管理する。
> 参照: `bluetui`。
> 詳細情報: <https://manned.org/bluetoothctl>。

- `bluetoothctl` の対話シェルに入る:

`bluetoothctl`

- 既知のすべてのデバイスを一覧表示する:

`bluetoothctl devices`

- Bluetooth コントローラの電源をオン/オフする:

`bluetoothctl power {{on|off}}`

- 利用可能なデバイスを10秒間スキャンする:

`bluetoothctl {{[-t|--timeout]}} 10 scan on`

- デバイスとペアリングする:

`bluetoothctl pair {{mac_address}}`

- ペアリング済みデバイスに接続/切断する:

`bluetoothctl {{connect|disconnect}} {{mac_address}}`

- デバイスからの再接続を許可する:

`bluetoothctl trust {{mac_address}}`

- デバイスを削除する:

`bluetoothctl remove {{mac_address}}`
