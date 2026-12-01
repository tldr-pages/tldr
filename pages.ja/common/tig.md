# tig

> 設定可能な `ncurses` ベースの Git 用 TUI。
> 参照: `gitui``, `git-gui`。
> 詳細情報: <https://jonas.github.io/tig/doc/manual.html>。

- 現在のコミットから始まるコミットの並びを、新しい順に表示する:

`tig`

- 特定のブランチの履歴を表示する:

`tig {{branch}}`

- 特定のファイルやディレクトリの履歴を表示する:

`tig {{path1 path2 ...}}`

- 2つの参照（ブランチやタグなど）の差分を表示する:

`tig {{base_ref}}..{{compared_ref}}`

- `git blame` を対話的に閲覧する（`<,>` を押すと親へジャンプ）:

`tig blame {{path/to/file}}`

- すべてのブランチとスタッシュのコミットを表示する:

`tig --all`

- スタッシュビューで開始し、保存されたすべてのスタッシュを表示する:

`tig stash`

- TUI でヘルプを表示する:

`<h>`
