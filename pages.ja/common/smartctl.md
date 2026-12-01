# smartctl

> SMART データを含むディスクの状態を監視する。
> 詳細情報: <https://manned.org/smartctl>。

- SMART 状態の概要を表示する:

`sudo smartctl {{[-H|--health]}} {{/dev/sdX}}`

- デバイス情報を表示する:

`sudo smartctl {{[-i|--info]}} {{/dev/sdX}}`

- バックグラウンドで短い/長いセルフテストを開始する:

`sudo smartctl {{[-t|--test]}} {{short|long}} {{/dev/sdX}}`

- セルフテストのログを表示する:

`sudo smartctl {{[-l|--log]}} selftest {{/dev/sdX}}`

- 現在/最後のセルフテスト状態とその他の SMART 機能を表示する:

`sudo smartctl {{[-c|--capabilities]}} {{/dev/sdX}}`

- 網羅的な SMART データを表示する:

`sudo smartctl {{[-a|--all]}} {{/dev/sdX}}`
