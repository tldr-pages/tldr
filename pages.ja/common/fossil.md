# fossil

> Wiki、バグトラッカー、Web インターフェースを内蔵した分散バージョン管理システム。
> `commit` などの一部のサブコマンドには、独自の使用ドキュメントがあります。
> 詳細情報: <https://fossil-scm.org/home/help>.

- 新しい空の Fossil リポジトリを初期化する:

`fossil init {{repository_name.fossil}}`

- リモートリポジトリのローカルコピーを作成する:

`fossil clone {{remote_url}}`

- 現在のリポジトリ状態の概要を表示する:

`fossil status`

- 新しいファイルをステージする:

`fossil add {{path/to/file}}`

- ファイルを削除対象としてステージする:

`fossil {{[rm|delete]}} {{path/to/file}}`

- ステージされたすべての変更をチェックインする:

`fossil {{[ci|commit]}} {{[-m|--comment]}} "{{comment}}"`

- ローカルリポジトリからリモートリポジトリへ変更をプッシュする:

`fossil push {{remote_url}}`

- リモートリポジトリからローカルリポジトリへ変更をプルする:

`fossil pull {{remote_url}}`
