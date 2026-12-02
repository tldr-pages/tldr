# pipenv

> シンプルで統一された Python 開発ワークフロー。
> プロジェクトのパッケージと仮想環境を管理する。
> 詳細情報: <https://pypi.org/project/pipenv>。

- 新しいプロジェクトを作成する:

`pipenv`

- Python 3 を使って新しいプロジェクトを作成する:

`pipenv --three`

- パッケージをインストールする:

`pipenv install {{package}}`

- プロジェクトのすべての依存関係をインストールする:

`pipenv install`

- プロジェクトのすべての依存関係をインストールする（開発パッケージを含む）:

`pipenv install --dev`

- パッケージをアンインストールする:

`pipenv uninstall {{package}}`

- 作成された仮想環境内でシェルを開始する:

`pipenv shell`

- プロジェクトの `requirements.txt`（依存関係の一覧）を生成する:

`pipenv lock --requirements`
