# velero

> Kubernetes アプリケーションとその永続ボリュームをバックアップし移行する。
> 詳細情報: <https://velero.io/docs/main/>。

- すべてのリソースを含むバックアップを作成する:

`velero backup create {{backup_name}}`

- すべてのバックアップを一覧表示する:

`velero backup get`

- バックアップを削除する:

`velero backup delete {{backup_name}}`

- 毎週のバックアップを作成し、それぞれ90日間（2160時間）保持する:

`velero schedule create {{schedule_name}} --schedules="{{@every 7d}}" --ttl {{2160h0m0s}}`

- 特定のスケジュールでトリガーされた最新の成功したバックアップからリストアを作成する:

`velero restore create --from-schedule {{schedule_name}}`
