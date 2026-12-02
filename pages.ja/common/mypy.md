# mypy

> Python コードの型チェックをする。
> 詳細情報: <https://mypy.readthedocs.io/en/stable/running_mypy.html>。

- 特定のファイルを型チェックする:

`mypy {{path/to/file.py}}`

- 特定のモジュールを型チェックする:

`mypy {{[-m|--module]}} {{module_name}}`

- 特定のパッケージを型チェックする:

`mypy {{[-p|--package]}} {{package_name}}`

- コードの文字列を型チェックする:

`mypy {{[-c|--command]}} "{{code}}"`

- 見つからないインポートを無視する:

`mypy --ignore-missing-imports {{path/to/file_or_directory}}`

- 詳細なエラーメッセージを表示する:

`mypy {{[--tb|--show-traceback]}} {{path/to/file_or_directory}}`

- カスタム設定ファイルを指定する:

`mypy --config-file {{path/to/config_file}}`

- ヘルプを表示する:

`mypy {{[-h|--help]}}`
