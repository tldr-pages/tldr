# procs

> 実行中のプロセスに関する情報を表示する。
> 詳細情報: <https://github.com/dalance/procs/blob/master/man/procs.1.adoc>。

- PID、ユーザー、CPU使用率、メモリ使用量、起動したコマンドとともに、全プロセスを一覧表示する:

`procs`

- 全プロセスをツリー形式で一覧表示する:

`procs --tree`

- 起動したコマンドに `zsh` を含むプロセスの情報を一覧表示する:

`procs zsh`

- 全プロセスの情報を、CPU時間の昇順または降順で並べて一覧表示する:

`procs {{--sorta|--sortd}} cpu`

- PID、コマンド、ユーザーのいずれかに `41` または `firefox` を含むプロセスの情報を一覧表示する:

`procs --or {{PID|command|user}} 41 firefox`

- PIDが `41` で、かつコマンドまたはユーザーに `zsh` を含むプロセスの情報を一覧表示する:

`procs --and 41 zsh`
