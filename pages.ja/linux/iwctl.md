# iwctl

> `iwd` ネットワークサプリカントを制御する。
> 参照: `nmcli`, `iw`。
> 詳細情報: <https://manned.org/iwctl>。

- `iwctl` を対話モードで実行する:

`iwctl`

- Wi-Fi ステーションを表示する:

`iwctl station list`

- ステーションでネットワークを探す:

`iwctl station {{station}} scan`

- ステーションが見つけたネットワークを表示する:

`iwctl station {{station}} get-networks`

- ステーションでネットワークに接続する。認証情報が必要な場合は尋ねられる:

`iwctl station {{station}} connect {{network_name}}`

- ヘルプを表示する:

`iwctl {{[-h|--help]}}`
