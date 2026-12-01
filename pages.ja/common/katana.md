# katana

> 自動化パイプラインでの実行に焦点を当てた高速クローラー。ヘッドレスと非ヘッドレスの両方のクローリングを提供する。
> 参照: `gau`, `scrapy`, `waymore`。
> 詳細情報: <https://docs.projectdiscovery.io/opensource/katana/usage>。

- URL のリストをクロールする:

`katana -list {{https://example.com,https://google.com,...}}`

- Chromium を使うヘッドレスモードで URL をクロールする:

`katana -u {{https://example.com}} {{[-hl|-headless]}}`

- プロキシ（http/socks5）経由でリクエストを送り、ファイルからカスタムヘッダーを使う:

`katana -proxy {{http://127.0.0.1:8080}} {{[-H|-headers]}} {{path/to/headers.txt}} -u {{https://example.com}}`

- クローリング戦略、クロールするサブディレクトリの深さ、レート制限（1秒あたりのリクエスト数）を指定する:

`katana {{[-s|-strategy]}} {{depth-first|breadth-first}} {{[-d|-depth]}} {{value}} {{[-rl|-rate-limit]}} {{value}} -u {{https://example.com}}`

- `subfinder` でサブドメインを見つけ、それぞれを最大秒数クロールし、結果を出力ファイルに書く:

`subfinder {{[-dL|-list]}} {{path/to/domains.txt}} | katana {{[-ct|-crawl-duration]}} {{value}} {{[-o|-output]}} {{path/to/output.txt}}`
