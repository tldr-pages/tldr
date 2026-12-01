# pipx

> 分離された環境に Python アプリケーションをインストールして実行する。
> 詳細情報: <https://manned.org/pipx>。

- 一時的な仮想環境でアプリを実行する:

`pipx run {{pycowsay}} {{moo}}`

- 仮想環境にパッケージをインストールし、エントリポイントをパスに追加する:

`pipx install {{package}}`

- パッケージをアンインストールする:

`pipx uninstall {{package}}`

- インストール済みパッケージを一覧表示する:

`pipx list`

- 実行ファイルと異なるパッケージ名で、一時的な仮想環境でアプリを実行する:

`pipx run --spec {{httpx-cli}} {{httpx}} {{http://www.github.com}}`

- 既存の仮想環境に依存関係を注入する:

`pipx inject {{package}} {{dependency1 dependency2 ...}}`

- pip 引数付きで仮想環境にパッケージをインストールする:

`pipx install --pip-args='{{pip-args}}' {{package}}`

- インストール済みのすべてのパッケージをアップグレード/再インストール/アンインストールする:

`pipx {{upgrade-all|uninstall-all|reinstall-all}}`
