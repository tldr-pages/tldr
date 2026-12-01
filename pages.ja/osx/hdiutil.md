# hdiutil

> ディスクイメージを作成し管理するユーティリティ。
> 詳細情報: <https://keith.github.io/xcode-man-pages/hdiutil.1.html>。

- イメージをマウントする:

`hdiutil attach {{path/to/image_file}}`

- イメージをアンマウントする:

`hdiutil detach /Volumes/{{volume_file}}`

- マウント済みイメージを一覧表示する:

`hdiutil info`

- ディレクトリの内容から ISO イメージを作成する:

`hdiutil makehybrid -o {{path/to/output_file}} {{path/to/directory}}`
