# hping3

> TCP、UDP、生 IP などのプロトコルをサポートする高度な ping ユーティリティ。
> 昇格した権限で実行するのが最適。
> 参照: `masscan`, `naabu`, `nmap`, `rustscan`, `zmap`。
> 詳細情報: <https://manned.org/hping3>。

- 宛先に ICMP ping リクエストを4回送って ping する:

`hping3 {{[-1|--icmp]}} {{[-c|--count]}} 4 {{ip_or_hostname}}`

- ポート80の UDP で IP アドレスに ping する:

`hping3 {{[-2|--udp]}} {{[-p|--destport]}} 80 {{[-S|--syn]}} {{ip_or_hostname}}`

- 特定のローカル送信元ポート5090からスキャンして、TCP ポート80をスキャンする:

`hping3 {{[-V|--verbose]}} {{[-S|--syn]}} {{[-p|--destport]}} 80 {{[-s|--baseport]}} 5090 {{ip_or_hostname}}`

- 特定の宛先ポートへの TCP スキャンを使って traceroute する:

`hping3 {{[-T|--traceroute]}} {{[-V|--verbose]}} {{[-S|--syn]}} {{[-p|--destport]}} {{80}} {{ip_or_hostname}}`

- 特定の IP アドレスの TCP ポートのセットをスキャンする:

`hping3 {{[-8|--scan]}} {{80,3000,9000}} {{[-S|--syn]}} {{ip_or_hostname}}`

- 指定したホストが生きているか確認するため TCP ACK スキャンを実行する:

`hping3 {{[-c|--count]}} {{2}} {{[-V|--verbose]}} {{[-p|--destport]}} {{80}} {{[-A|--ack]}} {{ip_or_hostname}}`

- ポート80で負荷テスト（charge test）を実行する:

`hping3 --flood {{[-p|--destport]}} 80 {{[-S|--syn]}} {{ip_or_hostname}}`
