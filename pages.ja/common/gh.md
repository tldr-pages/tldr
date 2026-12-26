# gh

> GitHub をコマンドラインからシームレスに操作します。
> `config` などの一部のサブコマンドには、独自のドキュメントがあります。
> 詳細情報: <https://cli.github.com/manual/gh>。

- GitHub リポジトリをローカルに複製する:

`gh repo clone {{所有者}}/{{リポジトリ名}}`

- 新しい Issue を作成する:

`gh issue {{[new|create]}}`

- カレントリポジトリのオープンな Issue を表示・絞り込みする:

`gh issue {{[ls|list]}}`

- Issue をデフォルトの Web ブラウザで表示する:

`gh issue view {{[-w|--web]}} {{Issue番号|URL}}`

- プルリクエストを作成する:

`gh pr {{[new|create]}}`

- プルリクエストをデフォルトの Web ブラウザで表示する:

`gh pr view {{[-w|--web]}} {{PR番号|URL|ブランチ}}`

- 特定のプルリクエストをローカルにチェックアウトする:

`gh {{[co|pr checkout]}} {{PR番号|URL|ブランチ}}`

- リポジトリのプルリクエストの状態を確認する:

`gh pr status`
