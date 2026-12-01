# vagrant

> 軽量で再現性がありポータブルな開発環境を管理する。
> `box`、`snapshot`、`halt` などのいくつかのサブコマンドには、独自の使用ドキュメントがある。
> 詳細情報: <https://developer.hashicorp.com/vagrant/docs/cli>。

- ベースとなる Vagrant box を使い、現在のディレクトリに `Vagrantfile` を作成する:

`vagrant init`

- Vagrant Public Registry の box を使い、`Vagrantfile` を作成する:

`vagrant init {{ubuntu/focal64}}`

- Vagrant 環境を開始しプロビジョニングする:

`vagrant up`

- マシンを一時停止する:

`vagrant suspend`

- マシンを停止する:

`vagrant halt`

- SSH でマシンに接続する:

`vagrant ssh`

- 実行中の Vagrant マシンの SSH 設定ファイルを出力する:

`vagrant ssh-config`

- すべてのローカル box を一覧表示する:

`vagrant box list`
