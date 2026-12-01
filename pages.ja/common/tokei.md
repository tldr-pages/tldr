# tokei

> コードに関する統計を表示します。
> 詳細情報： <https://github.com/XAMPPRocky/tokei#options>。

- ディレクトリとすべてのサブディレクトリ内のコードのレポートを表示する：

`tokei {{path/to/directory}}`

- `.min.js` ファイルを除外してディレクトリのレポートを表示する：

`tokei {{path/to/directory}} {{[-e|--exclude]}} {{*.min.js}}`

- ディレクトリ内の個々のファイルの統計を表示する：

`tokei {{path/to/directory}} {{[-f|--files]}}`

- Rust と Markdown タイプのすべてのファイルのレポートを表示する：

`tokei {{path/to/directory}} {{[-t|--types]}} {{Rust}},{{Markdown}}`
