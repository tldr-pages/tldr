# kubectx

> `kubectl` のコンテキストを管理し、切り替えるユーティリティ。
> 詳細情報: <https://manned.org/kubectx>。

- コンテキストを一覧表示する:

`kubectx`

- 名前付きコンテキストに切り替える:

`kubectx {{name}}`

- 前のコンテキストに切り替える:

`kubectx -`

- 名前付きコンテキストの名前を変更する:

`kubectx {{alias}}={{name}}`

- 現在の名前付きコンテキストを表示する:

`kubectx {{[-c|--current]}}`

- 名前付きコンテキストを削除する:

`kubectx -d {{name}}`
