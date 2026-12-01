# httpx

> 複数のプローブを一度に実行するために Go で書かれた、高速で多目的な HTTP ツールキット。
> 注記: 同じコマンド名を持つ、無関係な Python の HTTPX と混同しないこと。
> 詳細情報: <https://docs.projectdiscovery.io/opensource/httpx/running>。

- URL、ホスト、IP アドレス、サブネット（CIDR 表記）に対してプローブを実行し、プローブの状態を表示する:

`httpx -probe {{[-u|-target]}} {{url|host|ipaddress|subnet_with_cidr}}`

- `subfinder` からの入力で複数のホストに対してプローブを実行し、ステータスコードを表示する:

`subfinder {{[-d|-domain]}} {{example.com}} | httpx {{[-sc|-status-code]}}`

- ファイル内のホストリストに対してレート制限付きプローブを実行し、検出された技術と応答時間を表示する:

`httpx {{[-rl|-rate-limit]}} {{150}} {{[-l|-list]}} {{path/to/newline_separated_hosts_list}} {{[-td|-tech-detect]}} {{[-rt|-response-time]}}`

- URL に対してプローブを実行し、Web ページのタイトル、使用中の CDN/WAF、ページコンテンツのハッシュを表示する:

`httpx {{[-u|-target]}} {{url}} -title -cdn -hash {{sha256}}`

- カスタム定義のポートとタイムアウト秒数で、ホストリストに対してプローブを実行する:

`httpx -probe {{[-u|-target]}} {{host1,host2,...}} {{[-p|-ports]}} http:{{80,8000-8080}},https:{{443,8443}} -timeout {{10}}`

- 特定のレスポンスのコードを除外して、ホストリストに対してプローブを実行する:

`httpx {{[-u|-target]}} {{host1,host2,...}} {{[-fc|-filter-code]}} {{400,401,404}}`

- 特定のレスポンスのコードに一致させて、ホストリストに対してプローブを実行する:

`httpx {{[-u|-target]}} {{host1,host2,...}} {{[-mc|-match-code]}} {{200,301,304}}`

- 特定のパスのスクリーンショットを保存しながら URL に対してプローブを実行する（アセットは `output` に保存され、スクリーンショットのタイムアウト付き）:

`httpx {{[-u|-target]}} {{https://www.github.com}} -path {{/tldr-pages/tldr,/projectdiscovery/httpx}} {{[-ss|-screenshot]}} {{[-st|-screenshot-timeout]}} {{10}}`
