# act

> Docker を使って GitHub Actions をローカルで実行する。
> 詳細情報: <https://manned.org/act>。

- 利用可能なジョブを一覧表示する:

`act {{[-l|--list]}}`

- デフォルトのイベントを実行する:

`act`

- 特定のイベントを実行する:

`act {{event_type}}`

- 特定のジョブを実行する:

`act {{[-j|--job]}} {{job_id}}`

- 実際には実行せずに、アクションの実行をシミュレーションする:

`act {{[-n|--dryrun]}}`

- 詳細なログを表示する:

`act {{[-v|--verbose]}}`

- push イベントで特定のワークフローを実行する:

`act push {{[-W|--workflows]}} {{path/to/workflow}}`
