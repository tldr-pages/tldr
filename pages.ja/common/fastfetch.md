# fastfetch

> オペレーティングシステム、ソフトウェア、ハードウェアに関する情報を表示する。
> 詳細情報: <https://manned.org/fastfetch>。

- システム情報を表示する:

`fastfetch`

- すべてのモジュールを有効にして完全なシステム情報を表示する:

`fastfetch {{[-c|--config]}} all`

- カスタム設定ファイルを読み込む:

`fastfetch {{[-c|--config]}} {{path/to/config_file}}`

- 特定の構造を取得する:

`fastfetch {{[-s|--structure]}} {{os:kernel:de:cpu:gpu}}`

- 特定のロゴを使う:

`fastfetch {{[-l|--logo]}} {{logo}}`

- ロゴなしでシステム情報を表示する:

`fastfetch {{[-l|--logo]}} none`

- キーとタイトルに特定の色を使う:

`fastfetch --color {{blue}}`
