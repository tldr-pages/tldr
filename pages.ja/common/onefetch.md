# onefetch

> ローカル Git リポジトリのプロジェクト情報とコード統計を表示する。
> 詳細情報: <https://github.com/o2sh/onefetch/wiki/command-line-options>。

- 現在の作業ディレクトリの Git リポジトリの統計を表示する:

`onefetch`

- 指定したディレクトリの Git リポジトリの統計を表示する:

`onefetch {{path/to/directory}}`

- ボットによるコミットを無視する:

`onefetch --no-bots`

- マージコミットを無視する:

`onefetch --no-merges`

- 言語ロゴの ASCII アートを表示しない:

`onefetch --no-art`

- `n` 人の作者、言語、ファイル変更履歴を表示する（デフォルトはそれぞれ3、6、3）:

`onefetch --number-of-{{authors|languages|file-churns}} {{n}}`

- 指定したファイルとディレクトリを無視する:

`onefetch {{[-e|--exclude]}} {{path/to/file_or_directory|regex}}`

- 指定したカテゴリからのみ言語を検出する（デフォルトはプログラミングとマークアップ）:

`onefetch {{[-T|--type]}} {{programming|markup|prose|data}}`
