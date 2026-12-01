# siege

> HTTP 負荷テストおよびベンチマークツール。
> 詳細情報: <https://www.joedog.org/siege/manual/>.

- デフォルト設定で URL をテストする:

`siege {{https://example.com}}`

- URL のリストをテストする:

`siege {{[-f|--file]}} {{path/to/url_list.txt}}`

- URL のリストをランダムな順序でテストする（インターネットトラフィックをシミュレート）:

`siege {{[-i|--internet]}} {{[-f|--file]}} {{path/to/url_list.txt}}`

- URL のリストをベンチマークする（リクエスト間で待機しない）:

`siege {{[-b|--benchmark]}} {{[-f|--file]}} {{path/to/url_list.txt}}`

- 同時接続数を設定する:

`siege {{[-c|--concurrent]}} {{50}} {{[-f|--file]}} {{path/to/url_list.txt}}`

- siege の実行時間を設定する:

`siege {{[-t|--time]}} {{30s}} {{[-f|--file]}} {{path/to/url_list.txt}}`
