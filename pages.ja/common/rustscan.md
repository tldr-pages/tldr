# rustscan

> Rust で書かれたモダンなポートスキャナー。
> 注記: 以下の例の一部が動作するには `nmap` がインストールされている必要があります。
> 参照: `hping3``, `masscan``, `naabu``, `nmap``, `zmap`。
> 詳細情報: <https://github.com/bee-san/RustScan/wiki>。

- デフォルト値を使い、カンマ区切りの1つ以上のアドレスの全ポートをスキャンする:

`rustscan {{[-a|--addresses]}} {{ip_or_hostname1,ip_or_hostname2,...}}`

- サービスとバージョンの検出付きで、上位1000ポートをスキャンする:

`rustscan --top {{[-a|--addresses]}} {{address}}`

- 特定のポートリストをスキャンする:

`rustscan {{[-p|--ports]}} {{port1,port2,...}} {{[-a|--addresses]}} {{address}}`

- 特定の範囲のポートをスキャンする:

`rustscan {{[-r|--range]}} {{start}}-{{end}} {{[-a|--addresses]}} {{address}}`

- `nmap` の機能（Nmap の OS 検出とデフォルトスクリプト）を呼び出す:

`rustscan {{[-a|--addresses]}} {{address}} -- -O {{[-sC|--script=default]}}`

- カスタムのバッチサイズ（デフォルト: 4500）とタイムアウト（デフォルト: 1500ms）でスキャンする:

`rustscan {{[-b|--batch-size]}} {{batch_size}} {{[-t|--timeout]}} {{timeout}} {{[-a|--addresses]}} {{address}}`

- 特定のポート順序でスキャンする:

`rustscan --scan-order {{serial|random}} {{[-a|--addresses]}} {{address}}`

- グレップ可能モードでスキャンする（ポートの出力のみ、`nmap` なし）:

`rustscan {{[-g|--greppable]}} {{[-a|--addresses]}} {{address}}`
