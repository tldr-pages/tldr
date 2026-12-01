# procs

> 実行中のプロセスに関する情報を表示します。
> 詳細情報： <https://github.com/dalance/procs/blob/master/man/procs.1.adoc>。

- すべてのプロセスを、PID、ユーザー、CPU 使用率、メモリー使用率、開始したコマンドとともに一覧表示する：

`procs`

- すべてのプロセスをツリー形式で一覧表示する：

`procs --tree`

- 開始したコマンドに `zsh` を含むプロセスの情報を一覧表示する：

`procs zsh`

- すべてのプロセスの情報を CPU 時間の[a]昇順または[d]降順で一覧表示する：

`procs {{--sorta|--sortd}} cpu`

- PID、コマンド、ユーザーのいずれかに `41` または `firefox` を含むプロセスの情報を一覧表示する：

`procs --or {{PID|command|user}} 41 firefox`

- PID が `41` で、かつコマンドまたはユーザーに `zsh` を含むプロセスの情報を一覧表示する：

`procs --and 41 zsh`
