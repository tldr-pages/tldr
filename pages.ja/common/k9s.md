# k9s

> Kubernetesクラスタを表示・管理する。
> 詳細情報: <https://k9scli.io/topics/commands/>。

- kubeconfigのコンテキストを使ってクラスタを管理する:

`k9s --context {{kubeconfig_context_name}}`

- 読み取り専用モードでクラスタを管理する（変更を引き起こす可能性のあるコマンドをすべて無効化）:

`k9s --readonly --cluster {{cluster_name}}`

- 指定したKubernetes名前空間を使ってクラスタを管理する:

`k9s {{[-n|--namespace]}} {{kubernetes_namespace}} --cluster {{cluster_name}}`

- Podビューでk9sを起動し、デバッグログを有効にしてクラスタを管理する:

`k9s {{[-c|--command]}} {{pod}} {{[-l|--logLevel]}} debug --cluster {{cluster_name}}`
