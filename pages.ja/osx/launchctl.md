# launchctl

> launch デーモン（システム全体のサービス）と launch エージェント（ユーザーごとのプログラム）のための Apple の `launchd` マネージャーを制御する。
> `launchd` は適切な場所に配置された XML ベースの `*.plist` ファイルを読み込み、定義されたスケジュールに従って対応するコマンドを実行する。
> 詳細情報: <https://keith.github.io/xcode-man-pages/launchctl.1.html>。

- ユーザーがログインするたびに `launchd` に読み込まれる、ユーザー固有のエージェントを有効化する:

`launchctl load ~/Library/LaunchAgents/{{my_script}}.plist`

- 実行に root 権限が必要で、かつ/または、どのユーザーがログインしたときにも読み込まれるべきエージェントを有効化する（パスに `~` がないことに注意）:

`sudo launchctl load /Library/LaunchAgents/{{root_script}}.plist`

- システムが起動するたびに（ユーザーがログインしていなくても）読み込まれる、システム全体のデーモンを有効化する:

`sudo launchctl load /Library/LaunchDaemons/{{system_daemon}}.plist`

- 読み込み済みのすべてのエージェント/デーモンを表示する。指定されたプロセスが現在実行中の場合はその PID と、前回実行時に返された終了コードも表示する:

`launchctl list`

- 現在読み込まれているエージェントをアンロードする。例えば変更を加えるため（注記: plist ファイルは再起動後やログイン後に自動で `launchd` に読み込まれる）:

`launchctl unload ~/Library/LaunchAgents/{{my_script}}.plist`

- 適切なタイミングでなくても、既知の（読み込み済みの）エージェント/デーモンを手動で実行する（注記: このコマンドはファイル名ではなくエージェントのラベルを使う）:

`launchctl start {{script_file}}`

- 既知のエージェント/デーモンに関連するプロセスが実行中なら、手動で終了する:

`launchctl stop {{script_file}}`
