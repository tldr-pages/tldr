# hatch

> モダンで拡張可能な Python プロジェクトマネージャー。
> 参照: `poetry`。
> 詳細情報: <https://hatch.pypa.io/latest/cli/reference/>。

- 新しい Hatch プロジェクトを作成する:

`hatch new {{project_name}}`

- 既存のプロジェクト向けに Hatch を初期化する:

`hatch new --init`

- Hatch プロジェクトをビルドする:

`hatch build`

- ビルド成果物を削除する:

`hatch clean`

- `pyproject.toml` ファイルで定義された依存関係を持つデフォルト環境を作成する:

`hatch env create`

- 環境の依存関係を表として表示する:

`hatch dep show table`
