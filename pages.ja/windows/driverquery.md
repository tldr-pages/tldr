# driverquery

> インストール済みのデバイスドライバに関する情報を表示する。
> 詳細情報: <https://learn.microsoft.com/windows-server/administration/windows-commands/driverquery>。

- インストール済みのすべてのデバイスドライバの一覧を表示する:

`driverquery`

- 指定した形式でドライバの一覧を表示する:

`driverquery /fo {{table|list|csv}}`

- 署名されているかどうかを示す列とともにドライバの一覧を表示する:

`driverquery /si`

- 出力リストのヘッダーを除外する:

`driverquery /nh`

- リモートマシンのドライバの一覧を表示する:

`driverquery /s {{hostname}} /u {{username}} /p {{password}}`

- 詳細情報とともにドライバの一覧を表示する:

`driverquery /v`

- ヘルプを表示する:

`driverquery /?`
