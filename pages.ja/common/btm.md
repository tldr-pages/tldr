# btm

> CPU、メモリ、ディスク、ネットワーク、プロセスに関するシステム情報を表示する。
> `top` の高機能な代替。
> 参照: `btop`, `glances`, `atop`, `htop`, `top`, `sensors`。
> 詳細情報: <https://clementtsang.github.io/bottom/nightly/#usage-and-configuration>。

- デフォルトのレイアウト (CPU、メモリ、温度、ディスク、ネットワーク、プロセス) を表示する:

`btm`

- 基本モードを有効にして、グラフを取り除きデータを凝縮する (`top` に似た表示):

`btm {{[-b|--basic]}}`

- グラフで小さいドットの代わりに大きいドットを使う:

`btm {{[-m|--dot_marker]}}`

- バッテリーの充電量と健康状態も表示する:

`btm --battery`

- 250ミリ秒ごとに更新し、グラフに直近30秒間を表示する:

`btm {{[-r|--rate]}} 250 {{[-t|--default_time_value]}} 30000`
