# git standup

> 指定したユーザーのコミットを見る。
> `git-extras` の一部。
> 詳細情報: <https://manned.org/git-standup>。

- 指定した作者の過去10日間のコミットを表示する:

`git standup -a {{name|email}} -d 10`

- 指定した作者の過去10日間のコミットと、GPG 署名されているかを表示する:

`git standup -a {{name|email}} -d 10 -g`

- すべてのコントリビューターの過去10日間のコミットをすべて表示する:

`git standup -a all -d 10`

- ヘルプを表示する:

`git standup -h`
