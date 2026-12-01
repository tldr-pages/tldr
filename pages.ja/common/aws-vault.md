# aws-vault

> 開発環境で AWS 認証情報を安全に保存し、アクセスするための保管庫。
> 詳細情報: <https://github.com/99designs/aws-vault>。

- 安全なキーストアに認証情報を追加する:

`aws-vault add {{profile}}`

- 環境に AWS 認証情報を入れてコマンドを実行する:

`aws-vault exec {{profile}} -- {{aws s3 ls}}`

- ブラウザウィンドウを開き、AWS コンソールにログインする:

`aws-vault login {{profile}}`

- プロファイルと、その認証情報とセッションを一覧表示する:

`aws-vault list`

- AWS 認証情報をローテーションする:

`aws-vault rotate {{profile}}`

- 安全なキーストアから認証情報を削除する:

`aws-vault remove {{profile}}`
