# k3d

> Docker 内に k3s クラスターを簡単に作成するラッパー。
> 詳細情報: <https://k3d.io/stable/usage/commands/>。

- クラスターを作成する:

`k3d cluster create {{cluster_name}}`

- すべてのクラスターを一覧表示する:

`k3d cluster list`

- クラスターを JSON または YAML 形式で一覧表示する:

`k3d cluster list {{[-o|--output]}} {{json|yaml}}`

- ヘッダーなしでクラスターを一覧表示する:

`k3d cluster list --no-headers`

- クラスターを削除する:

`k3d cluster delete {{cluster_name}}`

- 新しいコンテナ化 k3s ノードを作成する:

`k3d node create {{node_name}}`

- Docker から k3d クラスターにイメージをインポートする:

`k3d image import {{image_name}} {{[-c|--cluster]}} {{cluster_name}}`

- 新しいレジストリを作成する:

`k3d registry create {{registry_name}}`
