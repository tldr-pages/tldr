# skopeo

> コンテナイメージ管理ツールボックス。
> リモートコンテナイメージを管理するためのさまざまなユーティリティコマンドを提供する。
> 詳細情報: <https://github.com/containers/skopeo/blob/main/docs/skopeo.1.md>。

- レジストリからリモートイメージを調査する:

`skopeo inspect docker://{{registry_hostname}}/{{image:tag}}`

- リモートイメージの利用可能なタグを一覧表示する:

`skopeo list-tags docker://{{registry_hostname}}/{{image}}`

- レジストリからイメージをダウンロードする:

`skopeo copy docker://{{registry_hostname}}/{{image:tag}} dir:{{path/to/directory}}`

- イメージをあるレジストリから別のレジストリへコピーする:

`skopeo copy docker://{{source_registry}}/{{image:tag}} docker://{{destination_registry}}/{{image:tag}}`

- レジストリからイメージを削除する:

`skopeo delete docker://{{registry_hostname}}/{{image:tag}}`

- レジストリにログインする:

`skopeo login --username {{username}} {{registry_hostname}}`
