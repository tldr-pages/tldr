# goenv

> Golang のバージョンをインストール、アンインストール、切り替えする。
> "1.16.15" や "1.22.8" のようなバージョン番号をサポートする。
> 詳細情報: <https://github.com/go-nv/goenv>。

- 利用可能なすべての goenv コマンドを一覧表示する:

`goenv commands`

- 特定のバージョンの Golang をインストールする:

`goenv install {{go_version}}`

- 現在のプロジェクトで特定のバージョンの Golang を使う:

`goenv local {{go_version}}`

- デフォルトの Golang バージョンを設定する:

`goenv global {{go_version}}`

- 利用可能なすべての Golang バージョンを一覧表示し、デフォルトを強調表示する:

`goenv versions`

- 指定した Go バージョンをアンインストールする:

`goenv uninstall {{go_version}}`

- 選択した Go バージョンで実行ファイルを実行する:

`goenv exec go run {{go_version}}`
