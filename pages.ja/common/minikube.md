# minikube

> Kubernetes をローカルで実行する。
> 詳細情報: <https://minikube.sigs.k8s.io/docs/>。

- クラスターを起動する:

`minikube start`

- クラスターの IP アドレスを取得する:

`minikube ip`

- ノードポートで公開された `my_service` というサービスにアクセスし、URL を取得する:

`minikube service {{my_service}} --url`

- Kubernetes ダッシュボードをブラウザで開く:

`minikube dashboard`

- 実行中のクラスターを停止する:

`minikube stop`

- クラスターを削除する:

`minikube delete`

- LoadBalancer サービスに接続する:

`minikube tunnel`
