# jdupes

> 強力な重複ファイル検索ツールで、`fdupes` の強化フォーク。
> 詳細情報: <https://codeberg.org/jbruchon/jdupes#usage>。

- 単一のディレクトリを検索する:

`jdupes {{path/to/directory}}`

- 複数のディレクトリを検索する:

`jdupes {{directory1 directory2 ...}}`

- すべてのディレクトリを再帰的に検索する:

`jdupes {{[-r|--recurse]}} {{path/to/directory}}`

- ディレクトリを再帰的に検索し、保持するファイルをユーザーが選べるようにする:

`jdupes {{[-d|--delete]}} {{[-r|--recurse]}} {{path/to/directory}}`

- 複数のディレクトリを検索し、directory1 ではなく directory2 の下のサブディレクトリをたどる:

`jdupes {{directory1}} {{[-R|--recurse:]}} {{directory2}}`

- 複数のディレクトリを検索し、結果でディレクトリの順序を保持する:

`jdupes {{[-O|--param-order]}} {{directory1 directory2 directory3 ...}}`
