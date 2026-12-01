# adb

> Android Debug Bridge: Android エミュレータのインスタンスまたは接続された Android デバイスと通信する。
> `shell` などの一部のサブコマンドには独自の使用ドキュメントがある。
> 詳細情報: <https://developer.android.com/tools/adb>。

- adb サーバープロセスが実行中か確認し、開始する:

`adb start-server`

- adb サーバープロセスを終了する:

`adb kill-server`

- 対象のエミュレータ/デバイスのインスタンスでリモートシェルを開始する:

`adb shell`

- Android アプリケーションをエミュレータ/デバイスにプッシュする:

`adb install -r {{path/to/file}}.apk`

- 対象デバイスからファイル/ディレクトリをコピーする:

`adb pull {{path/to/device_file_or_directory}} {{path/to/local_destination_directory}}`

- 対象デバイスへファイル/ディレクトリをコピーする:

`adb push {{path/to/local_file_or_directory}} {{path/to/device_destination_directory}}`

- 接続されたすべてのデバイスを一覧表示する:

`adb devices`

- 複数のデバイスがある場合に、コマンドの送信先デバイスを指定する:

`adb -s {{device_id}} {{shell}}`
