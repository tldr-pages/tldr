# iotop

> プロセスまたはスレッドごとの現在の I/O 使用状況の表を表示する。
> 詳細情報: <https://manned.org/iotop>。

- top 風の I/O モニターを開始する:

`sudo iotop`

- 実際に I/O をしているプロセスまたはスレッドのみを表示する:

`sudo iotop {{[-o|--only]}}`

- 非対話モードで I/O 使用状況を表示する:

`sudo iotop {{[-b|--batch]}}`

- プロセスの I/O 使用状況のみを表示する（デフォルトはすべてのスレッドを表示）:

`sudo iotop {{[-P|--processes]}}`

- 指定した PID の I/O 使用状況を表示する:

`sudo iotop {{[-p|--pid]}} {{process_id}}`

- 指定したユーザーの I/O 使用状況を表示する:

`sudo iotop {{[-u|--user]}} {{user}}`

- 帯域幅の代わりに累積 I/O を表示する:

`sudo iotop {{[-a|--accumulated]}}`
