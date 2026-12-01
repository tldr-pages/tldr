# freeze

> コードとターミナル出力の画像を生成する。
> サポートされる形式は PNG、SVG、WebP。
> 参照: `silicon`。
> 詳細情報: <https://github.com/charmbracelet/freeze#flags>。

- ファイルに基づいてコードの画像を生成する:

`freeze {{path/to/file}}`

- 出力パスを指定する:

`freeze {{path/to/file}} {{[-o|--output]}} {{path/to/output_image.png}}`

- ターミナル出力の画像を生成する:

`freeze {{[-x|--execute]}} {{command}}`

- 出力画像を対話的にカスタマイズする:

`freeze {{path/to/file}} {{[-i|--interactive]}}`

- シンタックスハイライトのテーマを選択する:

`freeze {{path/to/file}} {{[-t|--theme]}} {{dracula}}`

- 基本設定テンプレートを使う:

`freeze {{path/to/file}} {{[-c|--config]}} {{base|full|user}}`

- 特定の行番号範囲をキャプチャする:

`freeze {{path/to/file}} --lines {{start}},{{end}}`

- 行番号を表示する:

`freeze {{path/to/file}} --show-line-numbers`
