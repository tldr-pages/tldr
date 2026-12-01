# sqlite-utils

> SQLite データベースをさまざまな方法で操作する。
> 詳細情報: <https://sqlite-utils.datasette.io/en/stable/cli.html>。

- データベースを作成する:

`sqlite-utils create-database {{path/to/database.db}}`

- テーブルを作成する:

`sqlite-utils create-table {{path/to/database.db}} {{table_name}} {{id integer name text height float photo blob --pk id}}`

- テーブルを一覧表示する:

`sqlite-utils tables {{path/to/database.db}}`

- レコードをアップサートする:

`{{echo '[ {"id": 1, "name": "Linus Torvalds"}, {"id": 2, "name": "Steve Wozniak"}, {"id": 3, "name": "Tony Hoare"} ]'}} | sqlite-utils upsert {{path/to/database.db}} {{table_name}} - {{--pk id}}`

- レコードを選択する:

`sqlite-utils rows {{path/to/database.db}} {{table_name}}`

- レコードを削除する:

`sqlite-utils query {{path/to/database.db}} "{{delete from table_name where name = 'Tony Hoare'}}"`

- テーブルを削除する:

`sqlite-utils drop-table {{path/to/database.db}} {{table_name}}`

- ヘルプを表示する:

`sqlite-utils {{[-h|--help]}}`
