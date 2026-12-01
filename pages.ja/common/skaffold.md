# skaffold

> Kubernetes アプリケーションの継続的開発を支援する。
> 詳細情報: <https://skaffold.dev/docs/references/cli/>。

- アーティファクトをビルドする:

`skaffold build {{[-f|--filename]}} {{skaffold.yaml}}`

- コードが変更されるたびにアプリをビルドしてデプロイする:

`skaffold dev {{[-f|--filename]}} {{skaffold.yaml}}`

- パイプラインファイルを実行する:

`skaffold run {{[-f|--filename]}} {{skaffold.yaml}}`

- Skaffold の診断を実行する:

`skaffold diagnose {{[-f|--filename]}} {{skaffold.yaml}}`

- アーティファクトをデプロイする:

`skaffold deploy {{[-f|--filename]}} {{skaffold.yaml}}`
