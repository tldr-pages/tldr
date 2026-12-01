# viu

> ターミナルで画像を表示する。
> 詳細情報: <https://github.com/atanunq/viu#command-line-options>。

- 画像またはアニメーション GIF をレンダリングする:

`viu {{path/to/file}}`

- `curl` を使ってインターネットから画像または GIF をレンダリングする:

`curl {{[-s|--silent]}} {{https://example.com/image.png}} | viu -`

- 透明な背景で画像をレンダリングする:

`viu {{[-t|--transparent]}} {{path/to/file}}`

- ピクセル単位の特定の幅と高さで画像をレンダリングする:

`viu {{[-w|--width]}} {{width}} {{[-h|--height]}} {{height}} {{path/to/file}}`

- 画像または GIF をレンダリングし、そのファイル名を表示する:

`viu {{[-n|--name]}} {{path/to/file}}`
