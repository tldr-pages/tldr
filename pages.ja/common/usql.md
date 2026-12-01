# usql

> SQL データベースのためのユニバーサル CLI インターフェース。
> 詳細情報: <https://github.com/xo/usql#using>。

- 特定のデータベースに接続する:

`usql {{sqlserver|mysql|postgres|sqlite3|...}}://{{username}}:{{password}}@{{host}}:{{port}}/{{database_name}}`

- ファイルからコマンドを実行する:

`usql {{[-f|--file]}} {{path/to/query.sql}}`

- 特定の SQL コマンドを実行する:

`usql {{[-c|--command]}} "{{sql_command}}"`

- [対話] `usql` プロンプトで SQL コマンドを実行する:

`{{command}}`

- [対話] データベーススキーマを表示する:

`\d`

- [対話] クエリ結果を特定のファイルにエクスポートする:

`\g {{path/to/file_with_results}}`

- [対話] CSV ファイルから特定のテーブルにデータをインポートする:

`\copy {{path/to/data.csv}} {{table_name}}`
