# delta

> Git や diff の出力を表示するビューア。
> 参照: `diff`, `difft`。
> 詳細情報: <https://dandavison.github.io/delta/full---help-output.html>。

- ファイルやディレクトリを比較する:

`delta {{path/to/old_file_or_directory}} {{path/to/new_file_or_directory}}`

- ファイルやディレクトリを比較し、行番号を表示する:

`delta {{[-n|--line-numbers]}} {{path/to/old_file_or_directory}} {{path/to/new_file_or_directory}}`

- ファイルやディレクトリを比較し、差分を横並びで表示する:

`delta {{[-s|--side-by-side]}} {{path/to/old_file_or_directory}} {{path/to/new_file_or_directory}}`

- ファイルやディレクトリを比較し、Git の設定を無視する:

`delta --no-gitconfig {{path/to/old_file_or_directory}} {{path/to/new_file_or_directory}}`

- 比較し、コミットハッシュ、ファイル名、行番号を、ターミナルエミュレータのハイパーリンク仕様に沿ってハイパーリンクとして表示する:

`delta --hyperlinks {{path/to/old_file_or_directory}} {{path/to/new_file_or_directory}}`

- 現在の設定を表示する:

`delta --show-config`

- サポートされている言語と関連するファイル拡張子を表示する:

`delta --list-languages`
