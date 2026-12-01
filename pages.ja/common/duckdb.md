# duckdb

> インプロセスの分析 SQL エンジン DuckDB のクライアント。
> 詳細情報: <https://duckdb.org/docs/stable/clients/cli/arguments>。

- 一時的なインメモリデータベースで対話シェルを開始する:

`duckdb`

- データベースファイルで対話シェルを開始する。ファイルが存在しない場合は、新しいデータベースが作成される:

`duckdb {{path/to/dbfile}}`

- SQL を使って CSV、JSON、Parquet ファイルをクエリする:

`duckdb -c "{{SELECT * FROM 'data_source.ext'}}"`

- `file` ビューを使って CSV、JSON、Parquet ファイルを直接クエリする:

`duckdb {{data_source.ext}} -c "{{ SELECT * FROM file }}"`

- SQL スクリプトを実行する:

`duckdb -f {{path/to/script.sql}}`

- データベースファイルに対してクエリを実行し、対話シェルを開いたままにする:

`duckdb {{path/to/dbfile}} -cmd "{{SELECT DISTINCT * FROM tbl}}"`

- `stdin` から CSV を読み取り、`stdout` に CSV を書き出す:

`cat {{path/to/source.csv}} | duckdb -c "{{COPY (FROM read_csv('/dev/stdin')) TO '/dev/stdout' WITH (FORMAT CSV, HEADER)}}"`

- ノートブック付きの Web インターフェースである DuckDB UI を開始する:

`duckdb -ui`
