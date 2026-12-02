# stern

> Kubernetes の複数の Pod とコンテナのログを追う。
> 詳細情報: <https://github.com/stern/stern#usage>。

- 現在の名前空間内のすべての Pod のログを追う:

`stern .`

- 特定の状態のすべての Pod のログを追う:

`stern . --container-state {{running|waiting|terminated}}`

- 指定した `regex` に一致するすべての Pod のログを追う:

`stern {{pod_query}}`

- すべての名前空間から一致した Pod のログを追う:

`stern {{pod_query}} {{[-A|--all-namespaces]}}`

- 15分前からの一致した Pod のログを追う:

`stern {{pod_query}} {{[-s|--since]}} 15m`

- 特定のラベルを持つ一致した Pod のログを追う:

`stern {{pod_query}} {{[-l|--selector]}} {{release=canary}}`
