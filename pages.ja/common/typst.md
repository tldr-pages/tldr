# typst

> Typst ファイルを PDF にコンパイルする。
> 注記：出力先の指定は任意です。
> 詳細情報: <https://manned.org/typst>。

- テンプレート（例：`@preview/charged-ieee`）を使って、指定したディレクトリに新しい Typst プロジェクトを初期化する:

`typst init "{{template}}" {{path/to/directory}}`

- Typst ファイルをコンパイルする:

`typst compile {{path/to/source.typ}} {{path/to/output.pdf}}`

- Typst ファイルを監視し、変更時に再コンパイルする:

`typst watch {{path/to/source.typ}} {{path/to/output.pdf}}`

- システムと指定したディレクトリで検出可能なすべてのフォントを一覧表示する:

`typst --font-path {{path/to/fonts_directory}} fonts`
