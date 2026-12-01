# wafw00f

> Web サイトを保護している Web Application Firewall（WAF）製品を特定し、フィンガープリントする。
> 詳細情報: <https://github.com/EnableSecurity/wafw00f/wiki/Usage#arguments-list>。

- Web サイトが何らかの WAF を使っているか確認する:

`wafw00f {{https://www.example.com}}`

- 最初の一致で止めずに、検出可能なすべての WAF をテストする:

`wafw00f {{[-a|--findall]}} {{https://www.example.com}}`

- プロキシ（BurpSuite など）経由でリクエストを送る:

`wafw00f {{[-p|--proxy]}} {{http://localhost:8080}} {{https://www.example.com}}`

- 特定の WAF 製品をテストする（サポートされる全 WAF のリストは `wafw00f --list` を実行して取得する）:

`wafw00f {{[-t|--test]}} {{Cloudflare|Cloudfront|Fastly|ZScaler|...}} {{https://www.example.com}}`

- ファイルからカスタムヘッダーを渡す:

`wafw00f {{[-H|--headers]}} {{path/to/headers.txt}} {{https://www.example.com}}`

- ファイルからターゲット入力を読み、詳細出力を表示する（`v` が多いほど詳細になる）:

`wafw00f {{[-i|--input]}} {{path/to/urls.txt}} -{{vv}}`

- 検出できるすべての WAF を一覧表示する:

`wafw00f {{[-l|--list]}}`
