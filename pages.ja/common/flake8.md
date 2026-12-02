# flake8

> Python コードのスタイルと品質をチェックする。
> 詳細情報: <https://flake8.pycqa.org/en/latest/user/options.html>。

- ファイルまたはディレクトリを再帰的にリントする:

`flake8 {{path/to/file_or_directory}}`

- ファイルまたはディレクトリを再帰的にリントし、各エラーが発生した行を表示する:

`flake8 --show-source {{path/to/file_or_directory}}`

- ファイルまたはディレクトリを再帰的にリントし、ルールの一覧を無視する（利用可能なすべてのルールは <https://www.flake8rules.com/> にある）:

`flake8 --ignore {{rule1,rule2,...}} {{path/to/file_or_directory}}`

- ファイルまたはディレクトリを再帰的にリントするが、指定した `glob` または部分文字列に一致するファイルを除外する:

`flake8 --exclude {{substring1,glob2}} {{path/to/file_or_directory}}`
