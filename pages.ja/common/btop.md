# btop

> CPU、メモリ、ディスク、ネットワーク、プロセスに関する情報を表示するリソースモニター。
> `bpytop` の C++ 版。
> 参照: `btm`, `glances`, `atop`, `htop`, `top`, `sensors`。
> 詳細情報: <https://github.com/aristocratos/btop#command-line-options>。

- `btop` を開始する:

`btop`

- 指定した設定プリセットで `btop` を開始する:

`btop {{[-p|--preset]}} {{0..9}}`

- 16色と TTY フレンドリーなグラフ記号を使う TTY モードで `btop` を開始する:

`btop {{[-t|--tty]}}`

- 24ビットカラーモードの代わりに256色モードで `btop` を開始する:

`btop {{[-l|--low-color]}}`

- 更新間隔を500ミリ秒に設定する:

`btop {{[-u|--update]}} 500`

- `btop` を終了する:

`<q>`

- ヘルプを表示する:

`btop {{[-h|--help]}}`
