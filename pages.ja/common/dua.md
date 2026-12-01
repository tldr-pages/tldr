# dua

> Dua（Disk Usage Analyzer）: ディレクトリのディスク使用量を取得する。
> 詳細情報: <https://github.com/Byron/dua-cli>。

- 特定のディレクトリを分析する:

`dua {{path/to/directory}}`

- ディスク使用量の代わりに見かけのサイズを表示する:

`dua --apparent-size`

- ハードリンクされたファイルを、見つけるたびに数える:

`dua --count-hard-links`

- 1つ以上のディレクトリやファイルの消費容量を集計する:

`dua aggregate`

- ターミナルユーザーインターフェースを起動する:

`dua interactive`

- バイト数の表示形式:

`dua --format {{metric|binary|bytes|GB|GiB|MB|MiB}}`

- 特定の数のスレッドを使う（デフォルトはプロセスのスレッド数）:

`dua --threads {{count}}`
