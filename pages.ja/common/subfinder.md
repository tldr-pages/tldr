# subfinder

> Web サイトの有効なサブドメインを発見する。
> バグバウンティに役立ち、ペネトレーションテストでも安全に使えるパッシブなフレームワークとして設計されている。
> 詳細情報: <https://docs.projectdiscovery.io/opensource/subfinder/usage>.

- 特定のドメインのサブドメインを見つける:

`subfinder {{[-d|-domain]}} {{example.com}}`

- 見つかったサブドメインのみを表示する:

`subfinder -silent {{[-d|-domain]}} {{example.com}}`

- アクティブなサブドメインのみを表示する:

`subfinder {{[-nW|-active]}} {{[-d|-domain]}} {{example.com}}`

- 列挙にすべてのソースを使う:

`subfinder -all {{[-d|-domain]}} {{example.com}}`

- カンマ区切りのリゾルバーのリストを使う:

`subfinder -r {{8.8.8.8,1.1.1.1,...}} {{[-d|-domain]}} {{example.com}}`
