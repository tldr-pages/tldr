# ko

> Go アプリケーションを Kubernetes 上のコンテナイメージとしてビルドしデプロイする。
> 詳細情報: <https://ko.build/reference/ko/>。

- Go パッケージのインポートパスからコンテナイメージをビルドして公開する:

`ko build {{path/to/import_directory}}`

- コンテナイメージをビルドしてローカルの Docker デーモンに読み込む:

`ko build {{[-L|--local]}} {{path/to/import_directory}}`

- Go イメージ参照をダイジェストに解決して Kubernetes マニフェストを適用する:

`ko apply {{[-f|--filename]}} {{path/to/manifest.yaml}}`

- 解決済みのイメージ参照で Kubernetes リソースを作成する:

`ko create {{[-f|--filename]}} {{path/to/manifest.yaml}}`

- 適用せずに、解決済みの Kubernetes マニフェストを表示する:

`ko resolve {{[-f|--filename]}} {{path/to/manifest.yaml}}`

- Kubernetes 上で Go パッケージをビルドして実行する:

`ko run {{path/to/import_directory}}`

- マニフェストで定義された Kubernetes リソースを削除する:

`ko delete {{[-f|--filename]}} {{path/to/manifest.yaml}}`

- コンテナレジストリにログインする:

`ko login {{registry.example.com}} {{[-u|--username]}} {{username}} {{[-p|--password]}} {{password}}`
