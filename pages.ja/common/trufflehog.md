# trufflehog

> ファイル、Git リポジトリ、S3 バケット、Docker イメージ内の認証情報を見つけて検証する。
> 詳細情報: <https://github.com/trufflesecurity/trufflehog#memo-usage>。

- Git リポジトリをスキャンして検証済みシークレットを探す:

`trufflehog git {{https://github.com/trufflesecurity/test_keys}} --only-verified`

- GitHub 組織をスキャンして検証済みシークレットを探す:

`trufflehog github --org {{trufflesecurity}} --only-verified`

- GitHub リポジトリをスキャンして検証済みキーを探し、JSON 出力を得る:

`trufflehog git {{https://github.com/trufflesecurity/test_keys}} --only-verified --json`

- GitHub リポジトリを、その Issue と Pull Request とともにスキャンする:

`trufflehog github --repo {{https://github.com/trufflesecurity/test_keys}} --issue-comments --pr-comments`

- S3 バケットをスキャンして検証済みキーを探す:

`trufflehog s3 --bucket {{bucket_name}} --only-verified`

- IAM ロールを使って S3 バケットをスキャンする:

`trufflehog s3 --role-arn {{iam_role_arn}}`

- 個別のファイルやディレクトリをスキャンする:

`trufflehog filesystem {{path/to/file_or_directory1 path/to/file_or_directory2 ...}}`

- Docker イメージをスキャンして検証済みシークレットを探す:

`trufflehog docker --image {{trufflesecurity/secrets}} --only-verified`
