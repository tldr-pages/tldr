# tlsx

> TLS ベースのデータ収集と分析に焦点を当てた、高速で設定可能な TLS グラバー。
> 詳細情報: <https://github.com/projectdiscovery/tlsx#usage>。

- 1つ以上のホストの TLS バージョンと暗号を表示する:

`tlsx {{[-u|-host]}} {{host1,host2,...}} {{[-tv|-tls-version]}} -cipher`

- ホストのサポートされる TLS バージョンと暗号を列挙して表示する:

`tlsx {{[-u|-host]}} {{host}} {{[-ve|-version-enum]}} {{[-ce|-cipher-enum]}}`

- ファイルからホストのリストをスキャンし、期限切れ/自己署名/不一致/失効/信頼できない証明書を持つホストに印を付ける:

`tlsx {{[-l|-list]}} {{path/to/hosts.txt}} {{[-ex|-expired]}} {{[-ss|-self-signed]}} {{[-mm|-mismatched]}} {{[-re|-revoked]}} {{[-un|-untrusted]}}`

- ワイルドカード SSL 証明書を求めてホストのリストをスキャンする際、ホストごとの並行数、タイムアウト、リトライ、遅延のパラメーターを調整する:

`tlsx {{[-l|-list]}} {{path/to/hosts.txt}} {{[-c|-concurrency]}} {{300}} -timeout {{5}} -retry {{3}} -delay {{200ms}} {{[-wc|-wildcard-cert]}}`

- SSL 証明書のレスポンスから一意のホスト名を表示する:

`tlsx {{[-u|-host]}} {{host}} -dns`

- ホストの TLS 証明書から Subject Alternative Names（SAN）を表示し、JSON 出力をファイルに書く:

`tlsx {{[-u|-host]}} {{host}} -san {{[-j|-json]}} {{[-o|-output]}} {{path/to/file.json}}`

- `tlsx` 自体のセルフヘルスチェックを実行する:

`tlsx {{[-hc|-health-check]}}`
