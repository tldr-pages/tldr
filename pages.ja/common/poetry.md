# poetry

> Python パッケージと依存関係を管理する。
> `about`、`check`、`env` などのいくつかのサブコマンドには、独自の使用ドキュメントがある。
> 参照: `asdf`, `pipenv`, `hatch`。
> 詳細情報: <https://python-poetry.org/docs/cli/>。

- 指定した名前で、ディレクトリに新しい Poetry プロジェクトを作成する:

`poetry new {{project_name}}`

- 現在のディレクトリの `pyproject.toml` ファイルに、依存関係とそのサブ依存関係をインストールして追加する:

`poetry add {{dependency}}`

- 現在のディレクトリの `pyproject.toml` ファイルを使ってプロジェクトの依存関係をインストールする:

`poetry install`

- 対話的に（非対話的には `-n` を追加）現在のディレクトリを新しい Poetry プロジェクトとして初期化する:

`poetry init`

- すべての依存関係の最新バージョンを取得し、`poetry.lock` を更新する:

`poetry update`

- プロジェクトの仮想環境内でコマンドを実行する:

`poetry run {{command}}`

- `pyproject.toml` のプロジェクトのバージョンを上げる:

`poetry version {{patch|minor|major|prepatch|preminor|premajor|prerelease}}`
