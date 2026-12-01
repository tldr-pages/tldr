# masscan

> 非常に高速なネットワークスキャナー。
> 昇格した権限で使うのが最適。Nmap 互換のヘルプは `masscan --nmap` を実行する。
> 参照: `hping3`, `naabu`, `nmap`, `rustscan`, `zmap`。
> 詳細情報: <https://manned.org/masscan>。

- IP またはネットワークサブネットのポート80をスキャンする:

`masscan {{ip_address|network_prefix}} {{[-p|--ports]}} 80`

- クラスBサブネットの上位100ポートを1秒あたり100,000パケットでスキャンする:

`masscan {{10.0.0.0/16}} --top-ports 100 --rate 100000`

- 特定の除外ファイルの範囲を避けてクラスBサブネットをスキャンする:

`masscan {{10.0.0.0/16}} --top-ports {{100}} --excludefile {{path/to/file}}`

- Nmap のようなバージョン検出（バナー取得）でクラスBサブネットをスキャンする:

`masscan {{10.0.0.0/16}} {{[-p|--ports]}} {{22,80}} --banners --rate {{100000}}`

- ポート80と443で動作する Web サーバーを求めてインターネットをスキャンする:

`masscan {{0.0.0.0/0}} {{[-p|--ports]}} 80,443 --rate {{10000000}}`

- UDP ポート53で動作する DNS サーバーを求めてインターネットをスキャンする:

`masscan {{0.0.0.0/0}} {{[-p|--ports]}} U:53 --rate {{10000000}}`

- 特定のポート範囲を求めてインターネットをスキャンし、ファイルにエクスポートする:

`masscan {{0.0.0.0/0}} {{[-p|--ports]}} {{0-65535}} --output-format {{binary|grepable|json|list|xml}} --output-filename {{path/to/file}}`

- バイナリのスキャン結果をファイルから読み、`stdout` に出力する:

`masscan --readscan {{path/to/file}}`
