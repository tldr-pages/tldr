# nomad

> 分散型で高可用性、データセンター対応のスケジューラー。
> 詳細情報: <https://developer.hashicorp.com/nomad/commands>。

- クラスター内のノードの状態を表示する:

`nomad node status`

- ジョブファイルを検証する:

`nomad job validate {{path/to/file.nomad}}`

- クラスターでの実行に向けてジョブを計画する:

`nomad job plan {{path/to/file.nomad}}`

- クラスターでジョブを実行する:

`nomad job run {{path/to/file.nomad}}`

- クラスターで現在実行中のジョブの状態を表示する:

`nomad job status`

- 特定のジョブの詳細な状態情報を表示する:

`nomad job status {{job_name}}`

- 特定のアロケーションのログを追う:

`nomad alloc logs {{alloc_id}}`

- ストレージボリュームの状態を表示する:

`nomad volume status`
