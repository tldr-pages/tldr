# silicon

> ソースコードの画像を作成する。
> 参照: `freeze`。
> 詳細情報: <https://github.com/Aloxaf/silicon#examples>。

- 特定のソースファイルから画像を生成する:

`silicon {{path/to/source_file}} {{[-o|--output]}} {{path/to/output_image}}`

- 特定のプログラミング言語のシンタックスハイライト（例: `rust`、`py`、`js` など）でソースファイルから画像を生成する:

`silicon {{path/to/source_file}} {{[-o|--output]}} {{path/to/output_image}} {{[-l|--language]}} {{language|extension}}`

- 画像にウィンドウ装飾を生成しない:

`silicon {{path/to/source_file}} {{[-o|--output]}} {{path/to/output_image}} --no-window-controls`

- `stdin` から画像を生成する:

`{{command}} | silicon {{[-o|--output]}} {{path/to/output_image}}`

- ヘルプを表示する:

`silicon {{[-h|--help]}}`
