# chezmoi

> 複数の多様なマシンにわたって dotfiles を管理する。
> 参照: `stow`, `tuckr`, `vcsh`, `homeshick`。
> 詳細情報: <https://www.chezmoi.io/reference/>。

- `chezmoi` をセットアップし、`~/.local/share/chezmoi` に Git リポジトリを作成する:

`chezmoi init`

- Git リポジトリの既存の dotfiles から `chezmoi` をセットアップする:

`chezmoi init {{repository_url}}`

- 1つ以上の dotfiles の追跡を開始する:

`chezmoi add {{path/to/dotfile1 path/to/dotfile2 ...}}`

- ローカルの変更でリポジトリを更新する:

`chezmoi re-add {{path/to/dotfile1 path/to/dotfile2 ...}}`

- 追跡中の dotfile のソース状態を編集する:

`chezmoi edit {{path/to/dotfile_or_symlink}}`

- 保留中の変更を見る:

`chezmoi diff`

- 変更を適用する:

`chezmoi apply`

- リモートリポジトリから変更をプルして適用する:

`chezmoi update`
