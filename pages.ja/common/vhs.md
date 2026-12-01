# vhs

> テープファイルからターミナル GIF を生成する。
> 詳細情報: <https://github.com/charmbracelet/vhs>。

- テープファイルを作成する（エディタを使ってテープファイルにコマンドを追加する）:

`vhs new {{path/to/file.tape}}`

- 入力をテープファイルに記録する:

`vhs record >{{path/to/file.tape}}`

- 特定のシェルを使って入力をテープファイルに記録する:

`vhs record {{[-s|--shell]}} {{shell}} >{{path/to/file.tape}}`

- 記録を停止する:

`exit`

- テープファイルの構文を検証する:

`vhs validate {{path/to/file.tape}}`

- テープファイルから GIF を作成する:

`vhs {{path/to/file.tape}}`

- GIF を <https://vhs.charm.sh> に公開し、共有可能な URL を取得する:

`vhs publish {{path/to/file.gif}}`
