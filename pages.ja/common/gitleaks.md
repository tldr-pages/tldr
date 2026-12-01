# gitleaks

> Git リポジトリに漏洩したシークレットや API キーを検出する。
> 詳細情報: <https://github.com/gitleaks/gitleaks#usage>。

- リモートリポジトリをスキャンする:

`gitleaks detect --repo-url {{https://github.com/username/repository.git}}`

- ローカルディレクトリをスキャンする:

`gitleaks detect {{[-s|--source]}} {{path/to/repository}}`

- スキャン結果を JSON ファイルに出力する:

`gitleaks detect {{[-s|--source]}} {{path/to/repository}} --report {{path/to/report.json}}`

- カスタムルールファイルを使う:

`gitleaks detect {{[-s|--source]}} {{path/to/repository}} --config-path {{path/to/config.toml}}`

- 特定のコミットからスキャンを開始する:

`gitleaks detect {{[-s|--source]}} {{path/to/repository}} --log-opts {{--since=commit_id}}`

- コミット前に未コミットの変更をスキャンする:

`gitleaks protect --staged`

- スキャン中に漏洩として特定された部分を示す詳細出力を表示する:

`gitleaks protect --staged --verbose`
