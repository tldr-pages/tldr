# xh

> HTTP リクエストを送信するためのフレンドリーで高速なツール。
> 注記: Rust で書かれた `xh` は、`http` の効果的な代替として機能する。
> 参照: `http`, `curl`。
> 詳細情報: <https://github.com/ducaale/xh#usage>。

- GET リクエストを送信する（レスポンスヘッダーと内容を表示する）:

`xh {{https://postman-echo.com/get}}`

- JSON ボディ付きの POST リクエストを送信する（キーと値のペアがトップレベルの JSON オブジェクトに追加される。例: `{"name": "john", "age": 25}`）:

`xh post {{https://postman-echo.com/post}} {{name=john}} {{age=25}}`

- クエリパラメータ付きの GET リクエストを送信する（例: <https://postman-echo.com/response-headers?foo1=bar1&foo2=bar2>）:

`xh get {{https://postman-echo.com/response-headers}} {{foo1==bar1}} {{foo2==bar2}}`

- カスタムヘッダー付きの GET リクエストを送信する:

`xh get {{https://postman-echo.com}} {{header-name:header-value}}`

- GET リクエストを行い、レスポンスボディをファイルに保存する:

`xh {{[-d|--download]}} {{https://example.com}} {{[-o|--output]}} {{path/to/file}}`

- 実際には送信せずに、リクエスト送信をシミュレーションする:

`xh --offline {{get|delete|...}} {{https://example.com}}`

- 等価な `curl` コマンドを表示する（リクエストは送信されない）:

`xh --{{curl|curl-long}} {{--follow --verbose get https://example.com user-agent:curl}}`
