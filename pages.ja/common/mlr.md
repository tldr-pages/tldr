# mlr

> Miller は、CSV、TSV、表形式 JSON のような名前でインデックスされたデータに対する `awk`、`sed`、`cut`、`join`、`sort` のようなもの。
> 詳細情報: <https://miller.readthedocs.io/en/latest/manpage/>。

- CSV ファイルを表形式で整形表示する:

`mlr --icsv --opprint cat {{example.csv}}`

- JSON データを受け取り、出力を整形表示する:

`{{echo '{"key":"value"}'}} | mlr --ijson --opprint cat`

- フィールドでアルファベット順にソートする:

`mlr --icsv --opprint sort -f {{field}} {{example.csv}}`

- フィールドで数値の降順にソートする:

`mlr --icsv --opprint sort -nr {{field}} {{example.csv}}`

- CSV を JSON に変換し、計算を行い、その計算を表示する:

`mlr --icsv --ojson put '${{new_field1}} = ${{old_field_a}}/${{old_field_b}}' {{example.csv}}`

- JSON を受け取り、出力を縦形式 JSON でフォーマットする:

`{{echo '{"key1":"value1", "key2":"value2"}'}} | mlr --ijson --ojson --jvstack cat`

- 数値を [S] 文字列として扱い、圧縮された CSV ファイルの行をフィルタリングする:

`mlr --prepipe 'gunzip' {{[-c|--csv]}} filter {{[-S|--infer-none]}} '${{field_name}} =~ "{{regex}}"' {{example.csv.gz}}`
