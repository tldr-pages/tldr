# systeminfo

> ローカルまたはリモートマシンのオペレーティングシステム設定を表示する。
> 詳細情報: <https://learn.microsoft.com/windows-server/administration/windows-commands/systeminfo>。

- ローカルマシンのシステム設定を表示する:

`systeminfo`

- 指定した出力形式でシステム設定を表示する:

`systeminfo /fo {{table|list|csv}}`

- リモートマシンのシステム設定を表示する:

`systeminfo /s {{remote_name}} /u {{username}} /p {{password}}`

- ヘルプを表示する:

`systeminfo /?`
