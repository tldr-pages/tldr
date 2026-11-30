# xh

> HTTPリクエストを送信するための、使いやすく高速なツール。
> 注意: Rustで書かれた `xh` は、`http` の効果的な代替として使える。
> 参照: `http`, `curl`。
> 詳細情報: <https://github.com/ducaale/xh#usage>。

- GETリクエストを送信する (レスポンスヘッダと内容が表示される):

`xh {{https://postman-echo.com/get}}`

- JSONボディ付きのPOSTリクエストを送信する (キーと値のペアがトップレベルのJSONオブジェクトに追加される。例: `{"name": "john", "age": 25}`):

`xh post {{https://postman-echo.com/post}} {{name=john}} {{age=25}}`

- クエリパラメータ付きのGETリクエストを送信する (例: <https://postman-echo.com/response-headers?foo1=bar1&foo2=bar2>):

`xh get {{https://postman-echo.com/response-headers}} {{foo1==bar1}} {{foo2==bar2}}`

- カスタムヘッダ付きのGETリクエストを送信する:

`xh get {{https://postman-echo.com}} {{header-name:header-value}}`

- GETリクエストを行い、レスポンスボディをファイルに保存する:

`xh {{[-d|--download]}} {{https://example.com}} {{[-o|--output]}} {{path/to/file}}`

- 実際には送信せずに、リクエストの送信をシミュレートする:

`xh --offline {{get|delete|...}} {{https://example.com}}`

- 同等の `curl` コマンドを表示する (リクエストは送信されない):

`xh --{{curl|curl-long}} {{--follow --verbose get https://example.com user-agent:curl}}`
