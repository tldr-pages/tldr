# wrk

> HTTP ベンチマークツール。
> 詳細情報: <https://github.com/wg/wrk#basic-usage>.

- `30` 秒間、スレッド `12`、HTTP 接続 `400` を維持してベンチマークを実行する:

`wrk {{[-t|--threads]}} 12 {{[-c|--connections]}} 400 {{[-d|--duration]}} 30s "{{http://127.0.0.1:8080/index.html}}"`

- カスタムヘッダー付きでベンチマークを実行する:

`wrk {{[-t|--threads]}} {{2}} {{[-c|--connections]}} {{5}} {{[-d|--duration]}} {{5s}} {{[-H|--header]}} "{{Host: example.com}}" "{{http://example.com/index.html}}"`

- リクエストタイムアウト `2` 秒でベンチマークを実行する:

`wrk {{[-t|--threads]}} {{2}} {{[-c|--connections]}} {{5}} {{[-d|--duration]}} {{5s}} --timeout 2s "{{http://example.com/index.html}}"`
