# volta

> Node.js ランタイム、npm と Yarn パッケージマネージャー、または npm からの任意のバイナリをインストールする JavaScript ツールマネージャー。
> 詳細情報: <https://docs.volta.sh/reference/>。

- インストール済みのすべてのツールを一覧表示する:

`volta list`

- ツールの最新バージョンをインストールする:

`volta install {{node|npm|yarn|package_name}}`

- ツールの特定のバージョンをインストールする:

`volta install {{node|npm|yarn}}@version`

- プロジェクト用にツールのバージョンを選ぶ（`package.json` に保存される）:

`volta pin {{node|npm|yarn}}@version`

- ヘルプを表示する:

`volta help`

- サブコマンドのヘルプを表示する:

`volta help {{fetch|install|uninstall|pin|list|completions|which|setup|run|help}}`
