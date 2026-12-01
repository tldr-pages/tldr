# zmap

> インターネット規模の調査のための高速なオープンソースネットワークスキャナー。
> 参照: `hping3`, `masscan`, `naabu`, `nmap`, `rustscan`。
> 詳細情報: <https://manned.org/zmap>。

- 特定の TCP ポート（デフォルト: 80）についてサブネットまたは全 IPv4 空間をスキャンする:

`sudo zmap {{[-p|--target-ports]}} {{port}} {{subnet}}`

- サブネット全体の特定のポートまたはポート範囲をスキャンする:

`sudo zmap {{[-p|--target-ports]}} {{port1,port2-port3,...}} {{subnet}}`

- カスタムフィールド付きで結果を CSV ファイルに出力する:

`sudo zmap {{[-o|--output-file]}} {{path/to/output_file.csv}} {{[-f|--output-fields]}} "{{saddr,daddr,sport,dport}}" {{subnet}}`

- スキャンレートを1秒あたりの特定のパケット数に制限する:

`sudo zmap {{[-r|--rate]}} {{packets_per_second}} {{subnet}}`

- パケットを送らずに zmap の実行をシミュレートする:

`zmap {{[-d|--dryrun]}} {{subnet}}`

- CIDR 表記のブロックリストファイルを使ってサブネットを除外する:

`sudo zmap {{[-b|--blocklist-file]}} {{path/to/blocklist.txt}} {{subnet}}`

- スキャンパケットの特定の送信元 IP を設定する:

`sudo zmap {{[-S|--source-ip]}} {{source_ip}} {{subnet}}`

- プローブするターゲットの数/割合に上限を設ける（例: 1000個の IP/ポート ペア）:

`sudo zmap {{[-p|--target-ports]}} {{port1,port2-port3}} {{[-n|--max-targets]}} {{1000}} {{subnet}}`
