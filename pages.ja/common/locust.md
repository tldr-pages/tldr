# locust

> システムが処理できる同時ユーザー数を測定する負荷テストツール。
> 詳細情報: <https://docs.locust.io/en/stable/configuration.html#configuration>。

- `locustfile.py` を使い、Web インターフェースで "example.com" を負荷テストする:

`locust {{[-H|--host]}} {{http://example.com}}`

- 別のテストファイルを使う:

`locust {{[-H|--host]}} {{http://example.com}} {{[-f|--locustfile]}} {{test_file.py}}`

- Web インターフェースなしでテストを実行し、100ユーザーになるまで1秒に1ユーザーを生成する:

`locust {{[-H|--host]}} {{http://example.com}} --headless {{[-u|--users]}} 100 {{[-r|--spawn-rate]}} 1`

- Locust をマスターモードで開始する:

`locust {{[-H|--host]}} {{http://example.com}} --master`

- Locust ワーカーをマスターに接続する:

`locust {{[-H|--host]}} {{http://example.com}} --worker`

- 別のマシン上のマスターに Locust ワーカーを接続する:

`locust {{[-H|--host]}} {{http://example.com}} --worker --master-host {{master_hostname}}`
