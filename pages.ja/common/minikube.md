# minikube

> Kubernetes をローカルで実行する。
> 詳細情報: <https://minikube.sigs.k8s.io/docs/>。

- クラスターを開始する:

`minikube start`

- クラスターの IP アドレスを取得する:

`minikube ip`

- ノードポート経由で公開された `my_service` という名前のサービスにアクセスし、URL を取得する:

`minikube service {{my_service}} --url`

- ブラウザで Kubernetes ダッシュボードを開く:

`minikube dashboard`

- 実行中のクラスターを停止する:

`minikube stop`

- クラスターを削除する:

`minikube delete`

- LoadBalancer サービスに接続する:

`minikube tunnel`
