# delta

> Git と diff 出力のビューアー。
> 参照: `diff`, `difft`。
> 詳細情報: <https://dandavison.github.io/delta/full---help-output.html>。

- ファイルまたはディレクトリを比較する:

`delta {{path/to/old_file_or_directory}} {{path/to/new_file_or_directory}}`

- 行番号を表示しながらファイルまたはディレクトリを比較する:

`delta {{[-n|--line-numbers]}} {{path/to/old_file_or_directory}} {{path/to/new_file_or_directory}}`

- 差分を横に並べて表示しながらファイルまたはディレクトリを比較する:

`delta {{[-s|--side-by-side]}} {{path/to/old_file_or_directory}} {{path/to/new_file_or_directory}}`

- Git の設定を無視してファイルまたはディレクトリを比較する:

`delta --no-gitconfig {{path/to/old_file_or_directory}} {{path/to/new_file_or_directory}}`

- ターミナルエミュレータのハイパーリンク仕様に従い、コミットハッシュ、ファイル名、行番号をハイパーリンクとしてレンダリングして比較する:

`delta --hyperlinks {{path/to/old_file_or_directory}} {{path/to/new_file_or_directory}}`

- 現在の設定を表示する:

`delta --show-config`

- サポートされる言語と関連するファイル拡張子を表示する:

`delta --list-languages`
