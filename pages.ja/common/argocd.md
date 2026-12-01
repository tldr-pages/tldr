# argocd

> Argo CD サーバーを制御するインターフェース。
> `app` などの一部のサブコマンドには、独自の使用方法ドキュメントがある。
> 詳細情報: <https://argo-cd.readthedocs.io/en/stable/user-guide/commands/argocd/>。

- Argo CD サーバーにログインする:

`argocd login --insecure --username {{user}} --password {{password}} {{argocd_server:port}}`

- アプリケーションを一覧表示する:

`argocd app list`
