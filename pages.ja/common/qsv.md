# qsv

> 表形式データを問い合わせ、スライス、ソート、分析、フィルタ、変換、検証するための超高速ツールキット。
> 詳細情報: <https://qsv.dathere.com/>。

- CSV ファイルの行数を数える:

`qsv count {{path/to/file.csv}}`

- CSV ファイルから特定の列を選択する:

`qsv select {{column1,column2,...}} {{path/to/file.csv}}`

- `regex` またはリテラルテキストを含む行をフィルタする:

`qsv search {{regex_or_text}} {{path/to/file.csv}}`

- 1つ以上の列で CSV ファイルをソートする:

`qsv sort {{[-s|--select]}} {{column1,column2,...}} {{path/to/file.csv}}`

- 要約統計を計算し、各列のデータ型を推論する:

`qsv stats {{path/to/file.csv}}`

- ヘルプを表示する:

`qsv --help`

- バージョンを表示する:

`qsv --version`
