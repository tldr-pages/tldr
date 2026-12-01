# colima

> 最小限のセットアップで使える、macOS と Linux 向けのコンテナランタイム。
> 詳細情報: <https://github.com/abiosoft/colima>。

- デーモンをバックグラウンドで起動する:

`colima start`

- 設定ファイルを作成して使う:

`colima start --edit`

- 起動して containerd をセットアップする（containerd を `nerdctl` 経由で使うには `nerdctl` をインストールする）:

`colima start --runtime containerd`

- Kubernetes 付きで起動する（`kubectl` が必要）:

`colima start --kubernetes`

- CPU 数、RAM メモリ、ディスク容量（GiB 単位）をカスタマイズする:

`colima start --cpu {{number}} --memory {{memory}} --disk {{storage_space}}`

- コンテナを情報とステータス付きで一覧表示する:

`colima list`

- ランタイムのステータスを表示する:

`colima status`
