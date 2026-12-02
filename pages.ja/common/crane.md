# crane

> コンテナイメージ管理ツール。
> `pull`、`push`、`copy` などのいくつかのサブコマンドには、独自の使用ドキュメントがある。
> 詳細情報: <https://github.com/google/go-containerregistry/blob/main/cmd/crane/doc/crane.md/>。

- レジストリにログインする:

`crane auth login {{registry}} {{[-u|--username]}} {{user}} {{[-p|--password]}} {{password}}`

- レジストリ内のリポジトリを一覧表示する:

`crane catalog {{registry}} --full-ref`

- リポジトリ内のタグを一覧表示する:

`crane ls {{repository}} {{[-o|--omit-digest-tags]}}`

- リモートイメージを参照でプルし、内容をローカルに保存する:

`crane pull {{image}} {{tarball}}`

- ローカルのイメージ内容をリモートレジストリにプッシュする:

`crane push {{path/to/directory_or_tarball}} {{image}}`

- リモートイメージに効率的にタグを付ける:

`crane tag {{image}} {{tag}}`

- ダイジェスト値を保持しながらリモートイメージを効率的にコピーする:

`crane {{[cp|copy]}} {{source}} {{destination}} {{[-a|--all-tags]}}`

- レジストリからイメージ参照を削除する:

`crane delete {{image}}`
