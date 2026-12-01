# chafa

> ターミナルでの画像表示。
> 参照: `catimg`, `pixterm`。
> 詳細情報: <https://hpjansson.org/chafa/man/>。

- 画像をターミナルに直接レンダリングする:

`chafa {{path/to/file}}`

- 24ビットカラーで画像をレンダリングする:

`chafa {{[-c|--colors]}} full {{path/to/file}}`

- ディザリングを使って小さいカラーパレットでの画像レンダリングを改善する:

`chafa {{[-c|--colors]}} 16 --dither ordered {{path/to/file}}`

- 画素化して見えるように画像をレンダリングする:

`chafa --symbols vhalf {{path/to/file}}`

- 点字文字のみでモノクロ画像をレンダリングする:

`chafa {{[-c|--colors]}} none --symbols braille {{path/to/file}}`
