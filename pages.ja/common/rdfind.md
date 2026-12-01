# rdfind

> 重複した内容のファイルを見つけて取り除く。
> 詳細情報: <https://rdfind.pauldreik.se/rdfind.1.html>。

- 指定したディレクトリ内のすべての重複を特定し、要約を出力する:

`rdfind -dryrun true {{path/to/directory}}`

- すべての重複をハードリンクに置き換える:

`rdfind -makehardlinks true {{path/to/directory}}`

- すべての重複をシンボリックリンク/ソフトリンクに置き換える:

`rdfind -makesymlinks true {{path/to/directory}}`

- すべての重複を削除し、空ファイルを無視しない:

`rdfind -deleteduplicates true -ignoreempty false {{path/to/directory}}`
