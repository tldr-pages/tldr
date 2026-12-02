# dvc

> 機械学習プロジェクトのためのデータバージョン管理システム。
> `commit` などのいくつかのサブコマンドには、独自の使用ドキュメントがある。
> 詳細情報: <https://doc.dvc.org/command-reference>。

- 新しい DVC プロジェクトを初期化する:

`dvc init`

- リモートストレージの場所を設定する:

`dvc remote add {{storage_name}} {{url}}`

- 1つ以上のデータファイルまたはディレクトリを追跡に追加する:

`dvc add {{path/to/file_or_directory}}`

- プロジェクトのステータスを表示する:

`dvc status`

- 追跡中のファイルをリモートストレージにアップロードする:

`dvc push`

- 追跡中のファイルをリモートストレージからダウンロードする:

`dvc pull`

- ヘルプを表示する:

`dvc {{[-h|--help]}}`

- バージョンを表示する:

`dvc --version`
