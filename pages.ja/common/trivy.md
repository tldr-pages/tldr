# trivy

> コンテナイメージ、ファイルシステム、Git リポジトリの脆弱性と、設定上の問題をスキャンする。
> 詳細情報: <https://trivy.dev/docs/latest/guide/references/configuration/cli/trivy/>。

- Docker イメージの脆弱性と公開されたシークレットをスキャンする:

`trivy image {{image:tag}}`

- 重大度で出力を絞り込んで Docker イメージをスキャンする:

`trivy image {{[-s|--severity]}} {{HIGH,CRITICAL}} {{alpine:3.15}}`

- 未修正/未パッチの脆弱性を無視して Docker イメージをスキャンする:

`trivy image --ignore-unfixed {{alpine:3.15}}`

- ファイルシステムの脆弱性と設定ミスをスキャンする:

`trivy fs --scanners {{vuln,misconfig}} {{path/to/project_directory}}`

- IaC（Terraform、CloudFormation、ARM、Helm、Dockerfile）ディレクトリの設定ミスをスキャンする:

`trivy config {{path/to/iac_directory}}`

- ローカルまたはリモートの Git リポジトリの脆弱性をスキャンする:

`trivy repo {{path/to/local_repository_directory|remote_repository_url}}`

- 特定のコミットハッシュまでの Git リポジトリをスキャンする:

`trivy repo --commit {{commit_hash}} {{repository}}`

- SARIF テンプレートで出力を生成する:

`trivy image {{[-f|--format]}} {{template}} {{[-t|--template]}} "{{@sarif.tpl}}" {{[-o|--output]}} {{path/to/report.sarif}} {{image:tag}}`
