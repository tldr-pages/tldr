# git lfs

> Git リポジトリで大きなファイルを扱う。
> 詳細情報: <https://github.com/git-lfs/git-lfs/tree/main/docs>。

- Git LFS を初期化する:

`git lfs install`

- `glob` に一致するファイルを追跡する:

`git lfs track '{{*.bin}}'`

- Git LFS のエンドポイント URL を変更する（LFS サーバーが Git サーバーと別の場合に便利）:

`git config {{[-f|--file]}} .lfsconfig lfs.url {{lfs_endpoint_url}}`

- 追跡中のパターンを一覧表示する:

`git lfs track`

- コミット済みの追跡中ファイルを一覧表示する:

`git lfs ls-files`

- すべての Git LFS オブジェクトをリモートサーバーにプッシュする（エラーが出た場合に便利）:

`git lfs push --all {{remote_name}} {{branch_name}}`

- すべての Git LFS オブジェクトを取得する:

`git lfs fetch`

- ポインタファイルを実際の Git LFS オブジェクトに置き換える:

`git lfs checkout`
