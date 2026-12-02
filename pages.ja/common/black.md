# black

> Python コードを自動的にフォーマットする。
> 参照: `ruff`。
> 詳細情報: <https://black.readthedocs.io/en/stable/usage_and_configuration/the_basics.html>。

- ファイルまたはディレクトリ全体を自動フォーマットする:

`black {{path/to/file_or_directory}}`

- 文字列として渡されたコードをフォーマットする:

`black {{[-c|--code]}} "{{code}}"`

- ファイルまたはディレクトリをフォーマットした場合に変更が加えられるかどうかを表示する:

`black --check {{path/to/file_or_directory}}`

- ファイルまたはディレクトリのフォーマットをシミュレーションし、加えられる変更を表示する:

`black --diff {{path/to/file_or_directory}}`

- ファイルまたはディレクトリを自動フォーマットし、エラーメッセージだけを `stderr` に出す:

`black {{[-q|--quiet]}} {{path/to/file_or_directory}}`

- 一重引用符を二重引用符に置き換えずにファイルまたはディレクトリを自動フォーマットする（移行支援用。新規プロジェクトでは使わない）:

`black {{[-S|--skip-string-normalization]}} {{path/to/file_or_directory}}`
