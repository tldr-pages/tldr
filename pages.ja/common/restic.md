# restic

> 高速で安全なバックアッププログラム。
> 詳細情報: <https://restic.readthedocs.io/en/stable/manual_rest.html#usage-help>。

- 指定したローカルディレクトリにバックアップリポジトリを初期化する:

`restic init {{[-r|--repo]}} {{path/to/repository}}`

- ディレクトリをリポジトリにバックアップする:

`restic {{[-r|--repo]}} {{path/to/repository}} backup {{path/to/directory}}`

- リポジトリに現在保存されているバックアップスナップショットを表示する:

`restic {{[-r|--repo]}} {{path/to/repository}} snapshots`

- 特定のバックアップスナップショットを対象ディレクトリに復元する:

`restic {{[-r|--repo]}} {{path/to/repository}} restore {{latest|snapshot_id}} --target {{path/to/target}}`

- 特定のバックアップから特定のパスを対象ディレクトリに復元する:

`restic {{[-r|--repo]}} {{path/to/repository}} restore {{snapshot_id}} --target {{path/to/target}} --include {{path/to/restore}}`

- リポジトリをクリーンアップし、各一意なバックアップの最新スナップショットだけを保持する:

`restic forget --keep-last 1 --prune`
