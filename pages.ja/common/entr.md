# entr

> ファイルが変更されたときに任意のコマンドを実行する。
> 参照: `watchexec`。
> 詳細情報: <https://eradman.com/entrproject/>。

- いずれかのサブディレクトリ内のファイルが変更されたら `make` でリビルドする:

`{{ag --files-with-matches}} | entr {{make}}`

- 現在のディレクトリ内の `.c` ソースファイルが変更されたら `make` でリビルドとテストを行う:

`{{ls *.c}} | entr '{{make && make test}}'`

- `ruby main.rb` を実行する前に、以前に起動した ruby サブプロセスへ `SIGTERM` を送信する:

`{{ls *.rb}} | entr -r {{ruby main.rb}}`

- 変更されたファイル（`/_`）を引数としてコマンドを実行する:

`{{ls *.sql}} | entr {{psql -f}} /_`

- SQL スクリプトが更新された後に画面をクリア（[c]lear）してクエリを実行する:

`{{echo my.sql}} | entr -cp {{psql -f}} /_`

- ソースファイルが変更されたらプロジェクトをリビルドし、出力を最初の数行に制限する:

`{{find src/}} | entr -s '{{make | sed 10q}}'`

- Node.js サーバーを起動し、自動でリロード（[r]eload）する:

`{{ls *.js}} | entr -r {{node app.js}}`
