# naabu

> 信頼性とシンプルさに焦点を当てて Go で書かれた高速ポートスキャナー。
> 注記: SYN スキャンなど一部の機能は、`naabu` を root 権限で実行したときのみ有効になる。
> 参照: `hping3`, `masscan`, `nmap`, `rustscan`, `zmap`。
> 詳細情報: <https://docs.projectdiscovery.io/opensource/naabu/running>。

- リモートホストのデフォルト（上位100）ポートに対して SYN スキャンを実行する:

`sudo naabu -host {{host}}`

- ローカルホストの利用可能なネットワークインターフェースとパブリック IP アドレスを表示する:

`naabu {{[-il|-interface-list]}}`

- リモートホストの全ポートをスキャンする（`sudo` なしの CONNECT スキャン）:

`naabu {{[-p|-port]}} - -host {{host}}`

- リモートホストの上位1000ポートをスキャンする:

`naabu {{[-tp|-top-ports]}} 1000 -host {{host}}`

- リモートホストの TCP ポート80、443と UDP ポート53をスキャンする:

`naabu {{[-p|-port]}} 80,443,u:53 -host {{host}}`

- リモートホストが使っている CDN の種類があれば表示する:

`naabu {{[-p|-port]}} 80,443 -cdn -host {{host}}`

- 追加機能のために `naabu` から `nmap` を実行する（`nmap` がインストールされている必要がある）:

`sudo naabu {{[-v|-verbose]}} -host {{host}} -nmap-cli 'nmap {{-v -T5 -sC}}'`
