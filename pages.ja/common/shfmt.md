# shfmt

> シェルのパーサー、フォーマッター、インタプリタ。
> 詳細情報: <https://pkg.go.dev/mvdan.cc/sh#section-readme>。

- シェルスクリプトのフォーマット済みバージョンを表示する:

`shfmt {{path/to/file}}`

- フォーマットされていないファイルを一覧表示する:

`shfmt {{[-l|--list]}} {{path/to/directory}}`

- 端末に表示する代わりに、結果をファイルに書き込む:

`shfmt {{[-w|--write]}} {{path/to/file}}`

- コードを簡略化し、冗長な構文を取り除く（例: 式中の変数から "$" を取り除く）:

`shfmt {{[-s|--simplify]}} {{path/to/file}}`

- インデントに使うスペースの量を指定する（0 でタブ、それがデフォルトでもある）:

`shfmt {{[-i|--indent]}} {{4}} {{path/to/file}}`

- Google のスタイルガイドに従ってコードをフォーマットする:

`shfmt {{[-i|--indent]}} 2 {{[-ci|--case-indent]}} {{[-w|--write]}} {{path/to/file}}`
