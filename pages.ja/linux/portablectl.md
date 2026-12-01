# portablectl

> Linux システム上でポータブルサービスイメージを管理しデプロイするための systemd ユーティリティ。
> 詳細情報: <https://www.freedesktop.org/software/systemd/man/latest/portablectl.html>。

- ポータブルイメージ検索パスで発見された利用可能なポータブルサービスイメージを一覧表示する:

`portablectl list`

- ポータブルサービスイメージをホストシステムにアタッチする:

`portablectl attach {{path/to/image}}`

- ポータブルサービスイメージをホストシステムからデタッチする:

`portablectl detach {{path/to/image|image_name}}`

- 指定したポータブルサービスイメージの詳細とメタデータを表示する:

`portablectl inspect {{path/to/image}}`

- ポータブルサービスイメージがホストシステムにアタッチされているか確認する:

`portablectl is-attached {{path/to/image|image_name}}`
