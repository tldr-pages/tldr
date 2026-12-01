# spctl

> セキュリティ評価ポリシーのサブシステムを管理する。
> macOS の Gatekeeper を管理するユーティリティ。
> 詳細情報: <https://keith.github.io/xcode-man-pages/spctl.8.html>。

- Gatekeeper をオフにする:

`spctl --master-disable`

- アプリケーションの実行を許可するルールを追加する（ルールのラベル付けは任意）:

`spctl --add --label {{rule_name}} {{path/to/file}}`

- Gatekeeper をオンにする:

`spctl --master-enable`

- システム上のすべてのルールを一覧表示する:

`spctl --list`
