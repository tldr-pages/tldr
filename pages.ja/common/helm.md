# helm

> Kubernetes のパッケージマネージャー。
> `install` などの一部のサブコマンドには独自の使用ドキュメントがある。
> 詳細情報: <https://helm.sh/docs/helm/>。

- helm チャートを作成する:

`helm create {{chart_name}}`

- 新しい helm リポジトリを追加する:

`helm repo add {{repository_name}}`

- helm リポジトリを一覧表示する:

`helm repo {{[ls|list]}}`

- helm リポジトリを更新する:

`helm repo {{[up|update]}}`

- helm リポジトリを削除する:

`helm repo {{[rm|remove]}} {{repository_name}}`

- helm チャートをインストールする:

`helm install {{name}} {{repository_name}}/{{chart_name}}`

- helm チャートを `.tar` アーカイブとしてダウンロードする:

`helm get {{chart_release_name}}`

- helm の依存関係を更新する:

`helm {{[dep|dependency]}} {{[up|update]}}`
