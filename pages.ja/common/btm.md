# btm

> CPU、メモリー、ディスク、ネットワーク、プロセスに関するシステム情報を表示します。
> `top` の強化された代替。
> 参照: `btop`、`glances`、`atop`、`htop`、`top`、`sensors`。
> 詳細情報: <https://clementtsang.github.io/bottom/nightly/#usage-and-configuration>。

- デフォルトのレイアウト（CPU、メモリー、温度、ディスク、ネットワーク、プロセス）を表示する:

`btm`

- 基本モードを有効にして、グラフを削除しデータを凝縮する（`top` に似ています）:

`btm {{[-b|--basic]}}`

- グラフで小さいドットの代わりに大きいドットを使う:

`btm {{[-m|--dot_marker]}}`

- バッテリーの充電と健康状態も表示する:

`btm --battery`

- 250 ミリ秒ごとに更新し、グラフに過去 30 秒を表示する:

`btm {{[-r|--rate]}} 250 {{[-t|--default_time_value]}} 30000`
