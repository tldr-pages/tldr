# helm

> Kubernetes用のパッケージマネージャー。
> `install` などの一部のサブコマンドには、独自の使用方法ドキュメントがある。
> 詳細情報: <https://helm.sh/docs/helm/>。

- helmチャートを作成する:

`helm create {{chart_name}}`

- 新しいhelmリポジトリを追加する:

`helm repo add {{repository_name}}`

- helmリポジトリを一覧表示する:

`helm repo {{[ls|list]}}`

- helmリポジトリを更新する:

`helm repo {{[up|update]}}`

- helmリポジトリを削除する:

`helm repo {{[rm|remove]}} {{repository_name}}`

- helmチャートをインストールする:

`helm install {{name}} {{repository_name}}/{{chart_name}}`

- helmチャートを `.tar` アーカイブとしてダウンロードする:

`helm get {{chart_release_name}}`

- helmの依存関係を更新する:

`helm {{[dep|dependency]}} {{[up|update]}}`
