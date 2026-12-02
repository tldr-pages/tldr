# jenv

> `$JAVA_HOME` 環境変数を管理する。
> 詳細情報: <https://github.com/jenv/jenv>。

- Java バージョンを jEnv に追加する:

`jenv add {{path/to/jdk_home}}`

- 現在使われている JDK バージョンを表示する:

`jenv version`

- 管理中のすべての JDK を表示する:

`jenv versions`

- グローバルな JDK バージョンを設定する:

`jenv global {{java_version}}`

- 現在のシェルセッション用に JDK バージョンを設定する:

`jenv shell {{java_version}}`

- jEnv プラグインを有効にする:

`jenv enable-plugin {{plugin_name}}`
