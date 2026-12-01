# sponge

> 出力ファイルに書き込む前に、入力をすべて吸収する。
> 詳細情報: <https://manned.org/sponge>。

- ファイルの内容を元のファイルに追加する:

`cat {{path/to/file}} | sponge -a {{path/to/file}}`

- ファイル内の # で始まるすべての行を削除する:

`grep {{[-v|--invert-match]}} '^{{#}}' {{path/to/file}} | sponge {{path/to/file}}`
