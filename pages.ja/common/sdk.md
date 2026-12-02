# sdk

> 複数のソフトウェア開発キットの並行バージョンを管理する。
> Java、Groovy、Scala、Kotlin、Gradle、Maven、Vert.x など多数をサポートする。
> 詳細情報: <https://sdkman.io/usage/>。

- SDK のバージョンをインストールする:

`sdk install {{sdk_name}} {{sdk_version}}`

- 現在のターミナルセッションで特定の SDK バージョンを使う:

`sdk use {{sdk_name}} {{sdk_version}}`

- 利用可能な任意の SDK の安定版バージョンを表示する:

`sdk current {{sdk_name}}`

- インストール済みのすべての SDK の安定版バージョンを表示する:

`sdk current`

- 利用可能なすべての SDK を一覧表示する:

`sdk list`

- SDK のすべてのバージョンを一覧表示する:

`sdk list {{sdk_name}}`

- SDK を最新の安定版バージョンにアップグレードする:

`sdk upgrade {{sdk_name}}`

- 特定の SDK バージョンをアンインストールする:

`sdk rm {{sdk_name}} {{sdk_version}}`
