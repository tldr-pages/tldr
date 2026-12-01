# stern

> Kubernetes の複数の Pod とコンテナのログを追跡表示する。
> 詳細情報: <https://github.com/stern/stern#usage>。

- 現在の名前空間内のすべての Pod を追跡表示する:

`stern .`

- 特定のステータスのすべての Pod を追跡表示する:

`stern . --container-state {{running|waiting|terminated}}`

- 指定した `regex` に一致するすべての Pod を追跡表示する:

`stern {{pod_query}}`

- すべての名前空間から一致した Pod を追跡表示する:

`stern {{pod_query}} {{[-A|--all-namespaces]}}`

- 15分前から一致した Pod を追跡表示する:

`stern {{pod_query}} {{[-s|--since]}} 15m`

- 特定のラベルを持つ一致した Pod を追跡表示する:

`stern {{pod_query}} {{[-l|--selector]}} {{release=canary}}`
