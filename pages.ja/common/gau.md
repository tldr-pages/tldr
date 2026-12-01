# gau

> Get All URLs: 任意のドメインについて、AlienVault の Open Threat Exchange、Wayback Machine、Common Crawl から既知の URL を取得する。
> 詳細情報: <https://github.com/lc/gau#usage>。

- AlienVault の Open Threat Exchange、Wayback Machine、Common Crawl、URLScan からドメインの全 URL を取得する:

`gau {{example.com}}`

- 複数のドメインの URL を取得する:

`gau {{domain1 domain2 ...}}`

- 入力ファイルから複数ドメインの全 URL を、複数スレッドで取得する:

`gau <{{path/to/domains.txt}} --threads {{4}}`

- 出力結果をファイルに書く:

`gau {{example.com}} --o {{path/to/found_urls.txt}}`

- 特定のプロバイダー1つだけから URL を検索する:

`gau --providers {{wayback|commoncrawl|otx|urlscan}} {{example.com}}`

- 複数のプロバイダーから URL を検索する:

`gau --providers {{wayback,otx,...}} {{example.com}}`

- 特定の日付範囲内の URL を検索する:

`gau --from {{YYYYMM}} --to {{YYYYMM}} {{example.com}}`
