# dnsx

> 複数の DNS クエリを実行する、高速で多目的な DNS ツールキット。
> 注記: `dnsx` への入力は、場合によって `stdin`（パイプ `|`）経由で渡す必要がある。
> 参照: `dig`, `dog`, `dnstracer`。
> 詳細情報: <https://docs.projectdiscovery.io/opensource/dnsx/usage>。

- （サブ）ドメインの A レコードを問い合わせ、受け取ったレスポンスを表示する:

`echo {{example.com}} | dnsx -a {{[-re|-resp]}}`

- すべての DNS レコード（A、AAAA、CNAME、NS、TXT、SRV、PTR、MX、SOA、AXFR、CAA）を問い合わせる:

`dnsx <<<{{example.com}} -recon {{[-re|-resp]}}`

- 特定の種類の DNS レコードを問い合わせる:

`echo {{example.com}} | dnsx {{[-re|-resp]}} -{{a|aaaa|cname|ns|txt|srv|ptr|mx|soa|any|axfr|caa}}`

- レスポンスのみを出力する（問い合わせたドメインやサブドメインを表示しない）:

`echo {{example.com}} | dnsx {{[-ro|-resp-only]}}`

- 使用するリゾルバーと失敗時のリトライ回数を指定して、クエリの生レスポンスを表示する:

`echo {{example.com}} | dnsx -{{debug|raw}} {{[-r|-resolver]}} {{1.1.1.1,8.8.8.8,...}} -retry {{number}}`

- プレースホルダーを使って DNS レコードを総当たりする:

`dnsx {{[-d|-domain]}} {{FUZZ.example.com}} {{[-w|-wordlist]}} {{path/to/wordlist.txt}} {{[-re|-resp]}}`

- ドメインとワードリストのリストから DNS レコードを総当たりし、カラーコードなしで出力をファイルに追記する:

`dnsx {{[-d|-domain]}} {{path/to/domain.txt}} {{[-w|-wordlist]}} {{path/to/wordlist.txt}} {{[-re|-resp]}} {{[-o|-output]}} {{path/to/output.txt}} {{[-nc|-no-color]}}`

- サブドメインのリストの `CNAME` レコードを抽出し、1秒あたりの DNS クエリをレート制限する:

`subfinder -silent {{[-d|-domain]}} {{example.com}} | dnsx -cname {{[-re|-resp]}} {{[-rl|-rate-limit]}} {{number}}`
