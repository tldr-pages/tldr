# dtach

> デタッチと再アタッチができるセッションでプログラムを実行する。
> 参照: `screen`, `tmux`, `abduco`。
> 詳細情報: <https://manned.org/dtach>。

- 新しいセッションを開始してアタッチする:

`dtach -c {{path/to/socket}} {{bash}}`

- アタッチせずに新しいセッションを開始する:

`dtach -n {{path/to/socket}} {{bash}}`

- 既存のセッションにアタッチする:

`dtach -a {{path/to/socket}}`

- セッションにアタッチし、存在しなければ作成する:

`dtach -A {{path/to/socket}} {{bash}}`

- 現在のセッションからデタッチする:

`<Ctrl \>`

- `winch` 再描画方式を使ってアタッチする（フルスクリーンプログラムで便利）:

`dtach -a {{path/to/socket}} -r winch`
