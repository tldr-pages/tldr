# tox

> 複数の Python バージョンにわたって Python テストを自動化する。
> `tox.ini` を使って環境とテストコマンドを設定する。
> 詳細情報: <https://github.com/tox-dev/tox>。

- すべてのテスト環境でテストを実行する:

`tox`

- `tox.ini` 設定を作成する:

`tox-quickstart`

- 利用可能な環境を一覧表示する:

`tox {{[-a|--listenvs-all]}}`

- 特定の環境でテストを実行する（例: Python 3.6）:

`tox -e {{py36}}`

- 仮想環境を強制的に再作成する:

`tox {{[-r|--recreate]}} -e {{py27}}`
