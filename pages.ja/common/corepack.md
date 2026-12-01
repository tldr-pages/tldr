# corepack

> Node プロジェクトとそのパッケージマネージャーの橋渡しをする、ランタイム依存ゼロのパッケージ。
> 詳細情報: <https://github.com/nodejs/corepack>。

- Corepack の shim を Node.js のインストールディレクトリに追加し、グローバルコマンドとして使えるようにする:

`corepack enable`

- Corepack の shim を特定のディレクトリに追加する:

`corepack enable --install-directory {{path/to/directory}}`

- Node.js のインストールディレクトリから Corepack の shim を削除する:

`corepack disable`

- 特定のパッケージマネージャーを準備する:

`corepack prepare {{package_manager}}@{{version}} --activate`

- 現在のパスのプロジェクト向けに設定されたパッケージマネージャーを準備する:

`corepack prepare`

- パッケージマネージャーをグローバルコマンドとしてインストールせずに使う:

`corepack {{npm|pnpm|yarn}} {{package_manager_arguments}}`

- 指定したアーカイブからパッケージマネージャーをインストールする:

`corepack hydrate {{path/to/corepack.tgz}}`

- サブコマンドのヘルプを表示する:

`corepack {{subcommand}} --help`
