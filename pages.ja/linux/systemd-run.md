# systemd-run

> 一時的なスコープユニット、サービスユニット、またはパス、ソケット、タイマーでトリガーされるサービスユニットでプログラムを実行する。
> 詳細情報: <https://www.freedesktop.org/software/systemd/man/latest/systemd-run.html>。

- 一時的なサービスを開始する:

`sudo systemd-run {{command}} {{argument1 argument2 ...}}`

- 現在のユーザーのサービスマネージャーの下で一時的なサービスを開始する（権限不要）:

`systemd-run --user {{command}} {{argument1 argument2 ...}}`

- カスタムユニット名と説明で一時的なサービスを開始する:

`sudo systemd-run {{[-u|--unit]}} {{name}} --description {{string}} {{command}} {{argument1 argument2 ...}}`

- カスタム環境変数で、終了後もクリーンアップされない一時的なサービスを開始する:

`sudo systemd-run {{[-r|--remain-after-exit]}} {{[-E|--setenv]}} {{name}}={{value}} {{command}} {{argument1 argument2 ...}}`

- 一時的なサービスを定期的に実行する一時的なタイマーを開始する（カレンダーイベント形式は `man systemd.time` を参照）:

`sudo systemd-run --on-calendar={{calendar_event}} {{command}} {{argument1 argument2 ...}}`

- プログラムとターミナルを共有し（対話的な入出力を許可）、プログラム終了後も実行詳細が残るようにする:

`systemd-run {{[-r|--remain-after-exit]}} --pty {{command}}`

- プロセスのプロパティ（CPUQuota、MemoryMax など）を設定し、終了まで待つ:

`systemd-run {{[-p|--property]}} MemoryMax={{memory_in_bytes}} {{[-p|--property]}} CPUQuota={{percentage_of_cpu_time}}% --wait {{command}}`

- シェルパイプラインでプログラムを使う:

`{{command1}} | systemd-run {{[-P|--pipe]}} {{command2}} | {{command3}}`
