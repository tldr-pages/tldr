# k9s

> Kubernetes クラスターを表示し管理する。
> 詳細情報: <https://k9scli.io/topics/commands/>。

- kubeconfig コンテキストを使ってクラスターを管理する:

`k9s --context {{kubeconfig_context_name}}`

- 読み取り専用モードでクラスターを管理する（変更を引き起こす可能性のあるすべてのコマンドを無効化する）:

`k9s --readonly --cluster {{cluster_name}}`

- 指定した Kubernetes namespace を使ってクラスターを管理する:

`k9s {{[-n|--namespace]}} {{kubernetes_namespace}} --cluster {{cluster_name}}`

- Pod ビューで k9s を起動し、デバッグログを有効にしてクラスターを管理する:

`k9s {{[-c|--command]}} {{pod}} {{[-l|--logLevel]}} debug --cluster {{cluster_name}}`
