# task

> To-do リストマネージャー。
> 詳細情報: <https://taskwarrior.org/docs/>。

- 明日が期限の新しいタスクを追加する:

`task add {{description}} due:{{tomorrow}}`

- タスクの優先度を更新する:

`task {{task_id}} modify priority:{{H|M|L}}`

- タスクを完了する:

`task {{task_id}} done`

- タスクを削除する:

`task {{task_id}} delete`

- オープンなすべてのタスクを一覧表示する:

`task list`

- 週末までに期限が来るオープンなタスクを一覧表示する:

`task list due.before:{{eow}}`

- 日ごとのグラフィカルなバーンダウンチャートを表示する:

`task burndown.daily`

- すべてのレポートを一覧表示する:

`task reports`
