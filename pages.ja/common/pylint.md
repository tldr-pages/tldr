# pylint

> Python コードリンター。
> 詳細情報: <https://pylint.pycqa.org/en/latest/>。

- ファイルのリントエラーを表示する:

`pylint {{path/to/file.py}}`

- パッケージまたはモジュールをリントする（インポート可能でなければならず、`.py` サフィックスは付けない）:

`pylint {{package_or_module}}`

- ディレクトリパスからパッケージをリントする（`__init__.py` ファイルを含まなければならない）:

`pylint {{path/to/directory}}`

- ファイルをリントし、設定ファイル（通常は `pylintrc` という名前）を使う:

`pylint --rcfile {{path/to/pylintrc}} {{path/to/file.py}}`

- ファイルをリントし、特定のエラーコードを無効にする:

`pylint --disable {{C,W,no-error,design}} {{path/to/file}}`
