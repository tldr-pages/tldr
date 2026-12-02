# watchexec

> ファイルが変更されたときに任意のコマンドを実行する。
> 参照: `entr`。
> 詳細情報: <https://manned.org/watchexec>。

- 現在のディレクトリ内のいずれかのファイルが変更されたときに `ls -la` を呼ぶ:

`watchexec {{ls -la}}`

- 現在のディレクトリ内の JavaScript、CSS、HTML ファイルのいずれかが変更されたときに `make` を実行する:

`watchexec {{[-e|--exts]}} {{js,css,html}} make`

- `lib` または `src` ディレクトリ内のいずれかのファイルが変更されたときに `make` を実行する:

`watchexec {{[-w|--watch]}} {{lib}} {{[-w|--watch]}} {{src}} {{make}}`

- 現在のディレクトリ内のいずれかのファイルが変更されたときに `my_server` を呼び出し/再起動し、子プロセスの停止には `SIGKILL` を送る:

`watchexec {{[-r|--restart]}} --stop-signal {{SIGKILL}} {{my_server}}`

- 現在のディレクトリ内の Java ソースファイルのいずれかが変更されたときにコマンドの実行を再起動し、`SIGKILL` を送り、更新チェックは `10000` ミリ秒ごとだけ行う:

`watchexec {{[-r|--restart]}} --stop-signal {{SIGKILL}} --poll 10000 {{[-e|--exts]}} {{java}} {{command}}`
