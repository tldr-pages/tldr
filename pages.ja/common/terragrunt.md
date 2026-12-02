# terragrunt

> Terraform CLI の引数を DRY に保つ。
> 詳細情報: <https://terragrunt.gruntwork.io/docs/reference/cli/>。

- 実行計画を生成して表示する:

`terragrunt plan`

- インフラを構築または変更する:

`terragrunt apply`

- 現在のデプロイ（state から）を表示する:

`terragrunt show`

- モジュールの出力値を表示する:

`terragrunt output`

- Terraform が管理するインフラを破棄する:

`terragrunt destroy`

- Terragrunt モジュールのツリー（stack）からインフラを構築または変更する:

`terragrunt run --all apply`
