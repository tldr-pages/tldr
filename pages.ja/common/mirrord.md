# mirrord

> Kubernetes クラスター内の Pod であるかのように、コードをローカルで実行する。
> 実サービスに対して機能を出したりバグを直したりするときに、ビルド・プッシュ・デプロイのサイクルを省略する。
> 詳細情報: <https://metalbear.com/mirrord/docs/getting-started/quick-start#cli>。

- リモート Pod に接続してローカルバイナリを実行する:

`mirrord exec {{[-t|--target]}} pod/{{pod_name}} -- {{command}} {{argument1 argument2 ...}}`

- 特定の名前空間のデプロイメントを対象にする:

`mirrord exec {{[-t|--target]}} deployment/{{deployment_name}} {{[-n|--target-namespace]}} {{namespace}} -- {{command}}`

- 設定ファイルを使って実行する:

`mirrord exec {{[-f|--config-file]}} {{path/to/mirrord.json}} -- {{command}}`

- クラスター内部から到達可能なホストへローカルポートを転送する:

`mirrord port-forward {{[-t|--target]}} pod/{{pod_name}} --port-mapping {{local_port}}:{{remote_port}}`

- リモートターゲットの特定のポートへの着信 TCP トラフィックを表示する:

`mirrord dump {{[-t|--target]}} pod/{{pod_name}} {{[-p|--ports]}} {{8080}}`

- 対話的な設定ウィザードを起動する:

`mirrord wizard`

- mirrord のセットアップとクラスター接続性を診断する:

`mirrord diagnose`
