# rclone

> 多くのクラウドサービスとの間で、ファイルやディレクトリをコピー、同期、移動する。
> 詳細情報: <https://rclone.org/commands/rclone/>。

- rclone を設定するための対話的メニューを起動する:

`rclone config`

- rclone リモート上のディレクトリの内容を一覧表示する:

`rclone lsf {{remote_name}}:{{path/to/directory}}`

- ファイルまたはディレクトリをローカルマシンからリモートの宛先にコピーする:

`rclone copy {{path/to/source_file_or_directory}} {{remote_name}}:{{path/to/directory}}`

- 過去24時間以内に変更されたファイルをローカルマシンからリモートにコピーし、各ファイルについてユーザーに確認する:

`rclone copy {{[-i|--interactive]}} --max-age 24h {{remote_name}}:{{path/to/directory}} {{path/to/local_directory}}`

- 特定のファイルまたはディレクトリをミラーする（注記: copy と異なり、sync はローカルに存在しないファイルをリモートから削除する）:

`rclone sync {{path/to/file_or_directory}} {{remote_name}}:{{path/to/directory}}`

- リモートのファイルまたはディレクトリの削除をシミュレーションする（実際に削除するにはコマンドから `--dry-run` を取り除く）:

`rclone {{[-n|--dry-run]}} delete {{remote_name}}:{{path/to/file_or_directory}}`

- rclone リモートをマウントする（実験的）:

`rclone mount {{remote_name}}:{{path/to/directory}} {{path/to/mount_point}}`

- `<Ctrl c>` が効かない場合に rclone リモートをアンマウントする（実験的）:

`fusermount {{[-u|--update]}} {{path/to/mount_point}}`
