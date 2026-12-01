# localectl

> システムロケールとキーボードレイアウトの設定を制御する。
> 詳細情報: <https://www.freedesktop.org/software/systemd/man/latest/localectl.html>。

- システムロケールとキーボードマッピングの現在の設定を表示する:

`localectl`

- 利用可能なロケールを一覧表示する:

`localectl list-locales`

- システムロケール変数を設定する:

`localectl set-locale {{LANG}}={{en_US.UTF-8}}`

- 利用可能なキーマップを一覧表示する:

`localectl list-keymaps`

- コンソールとグラフィカルセッションのシステムキーボードマッピングを設定する:

`localectl set-keymap {{us}}`
