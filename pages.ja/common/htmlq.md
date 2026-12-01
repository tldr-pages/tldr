# htmlq

> CSS セレクタを使って HTML ファイルからコンテンツを抽出する。
> 詳細情報: <https://github.com/mgdm/htmlq#usage>。

- クラス `card` のすべての要素を返す:

`cat {{path/to/file.html}} | htmlq '.card'`

- 最初の段落のテキストコンテンツを取得する:

`cat {{path/to/file.html}} | htmlq {{[-t|--text]}} 'p:first-of-type'`

- ページ内のすべてのリンクを見つける:

`cat {{path/to/file.html}} | htmlq {{[-a|--attribute]}} href 'a'`

- ページからすべての画像と SVG を削除する:

`cat {{path/to/file.html}} | htmlq {{[-r|--remove-nodes]}} 'img' {{[-r|--remove-nodes]}} 'svg'`

- 整形してファイルに出力を書き出す:

`htmlq {{[-p|--pretty]}} {{[-f|--filename]}} {{path/to/input.html}} {{[-o|--output]}} {{path/to/output.html}}`
