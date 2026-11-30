# tokei

> コードに関する統計を表示する。
> 詳細情報: <https://github.com/XAMPPRocky/tokei#options>。

- ディレクトリとその全サブディレクトリ内のコードのレポートを表示する:

`tokei {{path/to/directory}}`

- `.min.js` ファイルを除外して、ディレクトリのレポートを表示する:

`tokei {{path/to/directory}} {{[-e|--exclude]}} {{*.min.js}}`

- ディレクトリ内の各ファイルの統計を表示する:

`tokei {{path/to/directory}} {{[-f|--files]}}`

- Rust と Markdown タイプの全ファイルのレポートを表示する:

`tokei {{path/to/directory}} {{[-t|--types]}} {{Rust}},{{Markdown}}`
