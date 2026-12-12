# deno

> JavaScript、TypeScript、WebAssembly のための安全なランタイム。
> `npm` や `jsr` による依存関係の管理と、ベンチマーク、バンドル、ドキュメント生成、カバレッジなどのツールを含みます。
> 詳細情報: <https://docs.deno.com/runtime/reference/cli/>。

- REPL (対話型シェル。Read-Eval-Print Loop とも呼ばれる) を起動する:

`deno`

- sample という名前の新しいプロジェクトを作成してテストする:

`deno init sample && cd sample && deno test`

- ファイルを安全に実行する。必要に応じて net や read などの許可を求められる:

`deno run {{ディレクトリ/サブディレクトリ/ファイル.ts}}`

- 許可を明示して、またはすべて許可してファイルを実行する (すべて許可するのは信頼できるソースの場合のみ):

`deno run {{--allow-env|--allow-net|--allow-write|--allow-all}} {{jsr:@deno/deployctl}}`

- `deno.json` のタスクや `package.json` のスクリプトを一覧表示して実行する:

`deno task`

- `deno.json` または `package.json` に記載された依存パッケージをインストールする (ロックファイルも対象):

`deno install`

- 型チェック、フォーマット、リントを行う (可能なら自動修正):

`deno check && deno fmt && deno lint --fix`

- スクリプト、インポートした依存関係、ランタイムをまとめて単体の実行ファイルにコンパイルする:

`deno compile {{ディレクトリ/サブディレクトリ/ファイル.ts}}`
