# cloc

> コードの行数を数える。
> 詳細情報: <https://github.com/AlDanial/cloc#options->。

- ディレクトリ内のすべてのコード行数を数える:

`cloc {{path/to/directory}}`

- 2つのディレクトリ構造を比較し、その差分を数える:

`cloc --diff {{path/to/directory1}} {{path/to/directory2}}`

- `.gitignore` で指定されたファイルなど、VCS に無視されるファイルを無視する:

`cloc --vcs git {{path/to/directory}}`

- 言語ごとではなくファイルごとに結果を表示する:

`cloc --by-file {{path/to/directory}}`
