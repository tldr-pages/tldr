# popeye

> Kubernetes デプロイメントマニフェストの潜在的な問題を報告する。
> 詳細情報: <https://github.com/derailed/popeye>。

- 現在の Kubernetes クラスターをスキャンする:

`popeye`

- 特定の名前空間をスキャンする:

`popeye {{[-n|--namespace]}} {{namespace}}`

- 特定の Kubernetes コンテキストをスキャンする:

`popeye --context {{context}}`

- スキャンに spinach 設定ファイルを使う:

`popeye {{[-f|--file]}} {{spinach.yaml}}`
