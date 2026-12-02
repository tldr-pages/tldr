# grype

> コンテナイメージとファイルシステムの脆弱性スキャナー。
> 詳細情報: <https://oss.anchore.com/docs/reference/grype/cli>。

- コンテナイメージをスキャンする:

`grype {{image:tag}}`

- イメージをスキャンし、結果を特定の形式で表示する:

`grype {{image:tag}} {{[-o|--output]}} {{json|table|cyclonedx|cyclonedx-json|sarif|template}}`

- 未修正の脆弱性を無視してイメージをスキャンする:

`grype {{image:tag}} --only-fixed`

- 指定したレベル以上の重大度の脆弱性で失敗するようイメージをスキャンする:

`grype {{image:tag}} {{[-f|--fail-on]}} {{negligible|low|medium|high|critical}}`

- ローカルディレクトリをスキャンし、レポートをファイルに保存する:

`grype {{path/to/directory}} --file {{path/to/report}}`

- 脆弱性データベースを更新する:

`grype db update`

- 現在のデータベースの状態を表示する:

`grype db status`

- ヘルプを表示する:

`grype {{[-h|--help]}}`
