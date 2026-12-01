# devspace

> Kubernetes 内でアプリケーションを開発、デプロイ、デバッグする。
> 詳細情報: <https://www.devspace.sh/docs/cli>。

- 現在のディレクトリに新しい DevSpace プロジェクトを初期化する:

`devspace init`

- ポートフォワーディング、ファイル同期、ターミナルアクセス付きで開発モードを開始する:

`devspace dev`

- 特定の namespace で開発モードを開始する:

`devspace dev {{[-n|--namespace]}} {{namespace}}`

- プロジェクトを Kubernetes にデプロイする:

`devspace deploy`

- 特定のプロファイルでプロジェクトをデプロイする:

`devspace deploy {{[-p|--profile]}} {{profile_name}}`

- 定義されたすべてのイメージをビルドする:

`devspace build`

- Pod のログをフォローする:

`devspace logs {{[-f|--follow]}}`

- ブラウザで DevSpace UI を開く:

`devspace ui`
