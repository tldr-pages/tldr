# caffeinate

> macOS のスリープを防ぐ。
> 詳細情報: <https://keith.github.io/xcode-man-pages/caffeinate.8.html>。

- ディスプレイのスリープを防ぐ:

`caffeinate -d`

- 1時間（3600秒）スリープを防ぐ:

`caffeinate -u -t 3600`

- プロセスをフォークしてその中で "make" を実行し、そのプロセスが実行中はスリープを防ぐ:

`caffeinate -i make`

- 指定した PID のプロセスが完了するまでスリープを防ぐ:

`caffeinate -w {{process_id}}`

- ディスクのスリープを防ぐ（終了するには `<Ctrl c>` を使う）:

`caffeinate -m`
