# git effort

> ファイルがどれだけ活動してきたかを表示する。ファイルごとのコミット数と「アクティブ日数」（そのファイルへの貢献があった日の総数）を表示する。
> `git-extras` の一部。
> 詳細情報: <https://github.com/tj/git-extras/blob/main/Commands.md#git-effort>。

- リポジトリ内の各ファイルを、コミット数とアクティブ日数とともに表示する:

`git effort`

- 特定の数以上のコミットで変更されたファイルを、コミット数とアクティブ日数とともに表示する:

`git effort --above {{5}}`

- 特定の作者が変更したファイルを、コミット数とアクティブ日数とともに表示する:

`git effort -- --author="{{username}}"`

- 特定の日時以降に変更されたファイルを、コミット数とアクティブ日数とともに表示する:

`git effort -- --since="{{last month}}"`

- 指定したファイルまたはディレクトリだけを、コミット数とアクティブ日数とともに表示する:

`git effort {{path/to/file_or_directory1 path/to/file_or_directory2 ...}}`

- 特定のディレクトリ内のすべてのファイルを、コミット数とアクティブ日数とともに表示する:

`git effort {{path/to/directory/*}}`
