# stern

> Kubernetes の複数の Pod とコンテナをテイルする。
> 詳細情報: <https://github.com/stern/stern#usage>。

- 現在の namespace 内のすべての Pod をテイルする:

`stern .`

- 特定の状態のすべての Pod をテイルする:

`stern . --container-state {{running|waiting|terminated}}`

- 指定した `regex` に一致するすべての Pod をテイルする:

`stern {{pod_query}}`

- すべての namespace から一致した Pod をテイルする:

`stern {{pod_query}} {{[-A|--all-namespaces]}}`

- 15分前からの一致した Pod をテイルする:

`stern {{pod_query}} {{[-s|--since]}} 15m`

- 特定のラベルを持つ一致した Pod をテイルする:

`stern {{pod_query}} {{[-l|--selector]}} {{release=canary}}`
