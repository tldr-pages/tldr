# powercfg

> 電源設定を構成し、電源スキームを管理する。
> 詳細情報: <https://learn.microsoft.com/windows-hardware/design/device-experiences/powercfg-command-line-options>。

- 現在の電源スキームを表示する:

`powercfg /getactivescheme`

- 利用可能なすべての電源スキームを一覧表示する:

`powercfg {{[/L|/list]}}`

- GUID でアクティブな電源スキームを設定する:

`powercfg /setactive {{guid}}`

- AC 電源時に、指定した分数後にディスプレイをオフにする:

`powercfg {{[/X|/change]}} monitor-timeout-ac {{minutes}}`

- バッテリー電源時に、指定した分数後にディスプレイをオフにする:

`powercfg {{[/X|/change]}} monitor-timeout-dc {{minutes}}`

- AC 電源時に、指定した分数後にシステムをスリープさせる:

`powercfg {{[/X|/change]}} standby-timeout-ac {{minutes}}`

- システムスリープ診断レポートを生成し、ファイルに保存する:

`powercfg /sleepstudy /output {{path\to\report.html}}`

- 完全な電力効率レポートを生成し、ファイルに保存する:

`powercfg /energy /output {{path\to\report.html}}`
