# dust

> どのディレクトリがディスク容量を使っているかを即座に把握できる。
> 参照: `du`, `ncdu`。
> 詳細情報: <https://github.com/bootandy/dust#usage>。

- 現在のディレクトリの情報を表示する:

`dust`

- 1つ以上のディレクトリの情報を表示する:

`dust {{path/to/directory1 path/to/directory2 ...}}`

- 30件のディレクトリを表示する (デフォルトは21件):

`dust {{[-n|--number-of-lines]}} 30`

- 現在のディレクトリの情報を、3階層の深さまで表示する:

`dust {{[-d|--depth]}} 3`

- 大きいディレクトリを降順で上に表示する:

`dust {{[-r|--reverse]}}`

- ファイルやディレクトリを無視する:

`dust {{[-X|--ignore-directory]}} {{path/to/file_or_directory}}`

- パーセントバーとパーセンテージを表示しない:

`dust {{[-b|--no-percent-bars]}}`
