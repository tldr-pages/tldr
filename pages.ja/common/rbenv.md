# rbenv

> Ruby のバージョンを簡単にインストールし、アプリケーション環境を管理する。
> 参照: `asdf`。
> 詳細情報: <https://manned.org/rbenv>。

- Ruby のバージョンをインストールする:

`rbenv install {{version}}`

- 各 Ruby の最新の安定版バージョンの一覧を表示する:

`rbenv install --list`

- インストール済みの Ruby バージョンの一覧を表示する:

`rbenv versions`

- システム全体で特定の Ruby バージョンを使う:

`rbenv global {{version}}`

- アプリケーション/プロジェクトのディレクトリで特定の Ruby バージョンを使う:

`rbenv local {{version}}`

- 現在選択されている Ruby バージョンを表示する:

`rbenv version`

- Ruby のバージョンをアンインストールする:

`rbenv uninstall {{version}}`

- 指定した実行ファイルを含むすべての Ruby バージョンを表示する:

`rbenv whence {{executable}}`
