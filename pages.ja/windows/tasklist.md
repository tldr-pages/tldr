# tasklist

> ローカルまたはリモートマシンで現在実行中のプロセスの一覧を表示する。
> 詳細情報: <https://learn.microsoft.com/windows-server/administration/windows-commands/tasklist>。

- 現在実行中のプロセスを表示する:

`tasklist`

- 指定した出力形式で実行中のプロセスを表示する:

`tasklist /fo {{table|list|csv}}`

- 指定した `.exe` または `.dll` ファイル名を使う実行中のプロセスを表示する:

`tasklist /m {{module_pattern}}`

- リモートマシンで実行中のプロセスを表示する:

`tasklist /s {{remote_name}} /u {{username}} /p {{password}}`

- 各プロセスが使うサービスを表示する:

`tasklist /svc`
