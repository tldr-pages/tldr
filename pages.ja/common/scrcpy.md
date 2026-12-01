# scrcpy

> デスクトップ上で Android デバイスを表示し制御する。
> 参照: `adb connect`。
> 詳細情報: <https://github.com/Genymobile/scrcpy>。

- 接続されたデバイスのミラーを表示する:

`scrcpy`

- ミラーリング中、デバイスの画面をオフにしてスリープを防ぐ:

`scrcpy {{[-S|--turn-screen-off]}} {{[-w|--stay-awake]}}`

- ID または IP アドレスに基づいて特定のデバイスのミラーを表示する（`adb devices` コマンドで確認できる）:

`scrcpy {{[-s|--serial]}} {{0123456789abcdef|192.168.0.1:5555}}`

- 実デバイス上でタッチを表示する:

`scrcpy {{[-t|--show-touches]}}`

- 表示画面を録画する:

`scrcpy {{[-r|--record]}} {{path/to/file.mp4}}`

- ドラッグアンドドロップでデバイスにファイルをプッシュする対象ディレクトリを指定する（非APK）:

`scrcpy --push-target {{path/to/directory}}`

- 電話のカメラを表示する（Android 12 以降が必要）:

`scrcpy --video-source camera`

- 電話のカメラから Video4Linux2 デバイスを作成する（`v4l2loopback` がインストールされている必要がある）:

`scrcpy --video-source camera --camera-size {{1920x1080}} --v4l2-sink {{/dev/video0}} --no-playback`
