# kind

> Docker コンテナの「ノード」を使ってローカル Kubernetes クラスタを実行する。
> Kubernetes 自体のテスト用に設計されているが、ローカル開発や継続的インテグレーションにも使える。
> 詳細情報: <https://github.com/kubernetes-sigs/kind>。

- ローカル Kubernetes クラスタを作成する:

`kind create cluster --name {{cluster_name}}`

- 1つ以上のクラスタを削除する:

`kind delete clusters {{cluster_name}}`

- クラスタ、ノード、または kubeconfig の詳細を取得する:

`kind get {{clusters|nodes|kubeconfig}}`

- kubeconfig またはログをエクスポートする:

`kind export {{kubeconfig|logs}}`
