# flux

> Kubernetes 向けの継続的・段階的デリバリーソリューション。
> 詳細情報: <https://fluxcd.io/flux/cmd/>。

- クラスタ上で Flux の前提条件が満たされているか確認する:

`flux check --pre`

- Kubernetes クラスタに Flux をブートストラップする:

`flux bootstrap {{github|gitlab}} --owner {{owner}} --repository {{repository}} --path {{path/to/cluster_directory}}`

- 新しい GitRepository ソースを作成する:

`flux create source git {{source_name}} --url {{https://github.com/repository}} --branch {{branch_name}}`

- すべての Flux カスタムリソースを一覧表示する:

`flux get all`

- 特定の Kustomization の調整（reconciliation）をトリガーし、ソースから変更を適用する:

`flux reconcile kustomization {{name}} --with-source`

- Kustomization の調整を一時停止する:

`flux suspend kustomization {{name}}`

- Kustomization の調整を再開する:

`flux resume kustomization {{name}}`

- 特定のサブコマンドのヘルプを表示する:

`flux {{subcommand}} --help`
