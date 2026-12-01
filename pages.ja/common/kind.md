# kind

> Docker コンテナを「ノード」として使ってローカル Kubernetes クラスターを実行する。
> Kubernetes 自体のテスト用に設計されているが、ローカル開発や継続的インテグレーションにも使える。
> 詳細情報: <https://github.com/kubernetes-sigs/kind>。

- ローカル Kubernetes クラスターを作成する:

`kind create cluster --name {{cluster_name}}`

- 1つ以上のクラスターを削除する:

`kind delete clusters {{cluster_name}}`

- クラスター、ノード、kubeconfig の詳細を取得する:

`kind get {{clusters|nodes|kubeconfig}}`

- kubeconfig またはログをエクスポートする:

`kind export {{kubeconfig|logs}}`
