# gdu

> コンソールインターフェースを持つディスク使用量アナライザー。
> 詳細情報: <https://github.com/dundee/gdu#usage>。

- 現在のディレクトリのディスク使用量を対話的に表示する:

`gdu`

- 指定したディレクトリのディスク使用量を対話的に表示する:

`gdu {{path/to/directory}}`

- マウントされたすべてのディスクのディスク使用量を対話的に表示する:

`gdu --show-disks`

- 一部のサブディレクトリを無視して、現在のディレクトリのディスク使用量を対話的に表示する:

`gdu --ignore-dirs {{path/to/directory1,path/to/directory2,...}}`

- `regex` でパスを無視する:

`gdu --ignore-dirs-pattern '{{.*[abc]+}}'`

- 隠しディレクトリを無視する:

`gdu --no-hidden`

- 結果だけを表示し、対話モードに入らない:

`gdu --non-interactive {{path/to/directory}}`

- 非対話モードで進行状況を表示しない（スクリプトで便利です）:

`gdu --no-progress {{path/to/directory}}`
