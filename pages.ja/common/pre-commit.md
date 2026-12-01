# pre-commit

> コミット前に実行される Git フックを作成する。
> 詳細情報: <https://pre-commit.com/#command-line-interface>。

- pre-commit を Git フックにインストールする:

`pre-commit install`

- ステージされたすべてのファイルに pre-commit フックを実行する:

`pre-commit run`

- ステージ済み・未ステージを問わず、すべてのファイルに pre-commit フックを実行する:

`pre-commit run --all-files`

- pre-commit のキャッシュをクリーンする:

`pre-commit clean`

- pre-commit 設定ファイルを最新のリポジトリのバージョンに更新する:

`pre-commit autoupdate`
