# taskkill

> プロセス ID または名前でプロセスを終了する。
> 詳細情報: <https://learn.microsoft.com/windows-server/administration/windows-commands/taskkill>。

- ID でプロセスを終了する:

`taskkill /pid {{process_id}}`

- 名前でプロセスを終了する:

`taskkill /im {{process_name}}`

- 指定したプロセスを強制終了する:

`taskkill /pid {{process_id}} /f`

- プロセスとその子プロセスを終了する:

`taskkill /im {{process_name}} /t`

- リモートマシン上のプロセスを終了する:

`taskkill /pid {{process_id}} /s {{remote_name}}`

- ヘルプを表示する:

`taskkill /?`
