# sips

> Apple Scriptable Image Processing System。
> ラスター/クエリ画像と ColorSync ICC プロファイル。
> 詳細情報: <https://keith.github.io/xcode-man-pages/sips.1.html>。

- 元のファイルを変更しないよう、出力ディレクトリを指定する:

`sips --out {{path/to/output_directory}}`

- 指定したサイズに画像をリサンプリングする。画像のアスペクト比が変わることがある:

`sips --resampleHeightWidth {{1920}} {{300}} {{image_file.ext}}`

- 高さと幅が指定したサイズを超えないよう画像をリサンプリングする（大文字の Z に注意）:

`sips --resampleHeightWidthMax {{1920}} {{300}} {{image_file.ext}}`

- ディレクトリ内のすべての画像を幅960pxに収まるようリサンプリングする（アスペクト比を保持）:

`sips --resampleWidth {{960}} {{path/to/images}}`

- 画像を CMYK から RGB に変換する:

`sips --matchTo "/System/Library/ColorSync/Profiles/Generic RGB Profile.icc" {{path/to/image.ext}} --out {{path/to/output_directory}}`

- 画像から ColorSync ICC プロファイルを削除する:

`sips --deleteProperty profile --deleteColorManagementProperties {{path/to/image_file.ext}}`
