# grex

> `regex` を生成する。
> 詳細情報: <https://github.com/pemistahl/grex#5-how-to-use>。

- シンプルな `regex` を生成する:

`grex {{string1 string2 ...}}`

- 大文字小文字を区別しない `regex` を生成する:

`grex {{[-i|--ignore-case]}} {{string1 string2 ...}}`

- 数字を `\d` に置き換える:

`grex {{[-d|--digits]}} {{string1 string2 ...}}`

- Unicode の単語文字を `\w` に置き換える:

`grex {{[-w|--words]}} {{string1 string2 ...}}`

- スペースを `\s` に置き換える:

`grex {{[-s|--spaces]}} {{string1 string2 ...}}`

- 入力内の繰り返しパターンを検出し、`{min,max}` 量指定子を使って短縮する:

`grex {{[-r|--repetitions]}} {{string1 string2 ...}}`

- ファイルからテストケース（改行区切り）の `regex` を生成する:

`grex {{[-f|--file]}} {{path/to/file}}`

- アンカーと非キャプチャグループを生成しない:

`grex --no-anchors {{[-g|--capture-groups]}} {{string1 string2 ...}}`
