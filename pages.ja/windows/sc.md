# sc

> サービスコントロールマネージャーおよびサービスと通信する。
> 詳細情報: <https://learn.microsoft.com/windows-server/administration/windows-commands/sc-query>。

- サービスの状態を表示する（サービス名がない場合はすべてのサービスを一覧表示する）:

`sc query {{service_name}}`

- サービスを非同期に開始する:

`sc start {{service_name}}`

- サービスを非同期に停止する:

`sc stop {{service_name}}`

- サービスを作成する:

`sc create {{service_name}} binpath= {{path\to\service_binary_file}}`

- サービスを削除する:

`sc delete {{service_name}}`

- サービスの種類を設定する:

`sc config {{service_name}} type= {{service_type}}`
