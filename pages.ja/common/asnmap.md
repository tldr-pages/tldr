# asnmap

> ASN 情報を使って組織のネットワーク範囲をマッピングする Go CLI ツール。
> 注記: ツールが動作するには ProjectDiscovery Cloud Platform の API キーが必要。
> 詳細情報: <https://github.com/projectdiscovery/asnmap#usage>。

- ASN の CIDR 範囲を調べる:

`asnmap {{[-a|-asn]}} {{AS5650}} -silent`

- IP アドレスの CIDR 範囲を調べる:

`asnmap {{[-i|-ip]}} {{100.19.12.21}} -silent`

- ドメインの CIDR 範囲を調べる:

`asnmap {{[-d|-domain]}} {{example.com}} -silent`

- 組織の CIDR 範囲を調べる:

`asnmap -org {{GOOGLE}} -silent`

- ターゲットのファイルから CIDR 範囲を調べる:

`asnmap {{[-f|-file]}} {{path/to/targets.txt}} -silent`

- 結果を JSON 形式で出力する:

`asnmap {{[-d|-domain]}} {{facebook.com}} {{[-j|-json]}} -silent`

- 結果を CSV 形式で出力する:

`asnmap {{[-a|-asn]}} {{AS394161}} {{[-c|-csv]}} -silent`

- asnmap を最新版に更新する:

`asnmap {{[-up|-update]}}`
