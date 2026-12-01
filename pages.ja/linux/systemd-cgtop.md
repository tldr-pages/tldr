# systemd-cgtop

> ローカルの Linux コントロールグループ階層のトップコントロールグループを、CPU、メモリ、ディスク I/O の負荷順に表示する。
> 参照: `top`。
> 詳細情報: <https://www.freedesktop.org/software/systemd/man/latest/systemd-cgtop.html>。

- 対話ビューを開始する:

`systemd-cgtop`

- ソート順を変更する:

`systemd-cgtop --order {{cpu|memory|path|tasks|io}}`

- CPU 使用率をパーセンテージではなく時間で表示する:

`systemd-cgtop --cpu=percentage`

- 更新間隔を秒（または時間単位 `ms`、`us`、`min` のいずれか）で変更する:

`systemd-cgtop {{[-d|--delay]}} {{interval}}`

- ユーザースペースプロセスのみを数える（カーネルスレッドなし）:

`systemd-cgtop -P`
