# ncdu

> ncurses インターフェースを持つディスク使用量アナライザー。
> 参照： `duf`、`df`。
> 詳細情報： <https://dev.yorhel.nl/ncdu/man>。

- 現在の作業ディレクトリを分析する：

`ncdu`

- 出力を色付けする：

`ncdu --color {{dark|off}}`

- 指定したディレクトリを分析する：

`ncdu {{path/to/directory}}`

- 結果をファイルに保存する：

`ncdu -o {{path/to/file}}`

- パターンに一致するファイルを除外する（引数は複数回指定してパターンを追加できます）：

`ncdu --exclude '{{*.txt}}'`
