# pulumi

> 使い慣れたプログラミング言語を使って、あらゆるクラウド上にインフラを定義する。
> `up` のようないくつかのサブコマンドには、独自の使用ドキュメントがある。
> 詳細情報: <https://www.pulumi.com/docs/iac/cli/>。

- テンプレートを使って新しいプロジェクトを作成する:

`pulumi new`

- 隔離されたデプロイ先を使って新しいスタックを作成する:

`pulumi stack init`

- 変数（キー、リージョンなど）を対話的に設定する:

`pulumi config`

- プログラムやインフラへの変更をプレビューしてデプロイする:

`pulumi up`

- デプロイの変更を実行せずにシミュレーションする:

`pulumi preview`

- プログラムとそのインフラを破棄する:

`pulumi destroy`

- Pulumi Cloud から独立して、Pulumi をローカルで使う:

`pulumi login {{[-l|--local]}}`
