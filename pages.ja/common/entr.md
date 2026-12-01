# entr

> ファイルが変更されたときに任意のコマンドを実行する。
> 参照: `watchexec`。
> 詳細情報: <https://eradman.com/entrproject/>。

- いずれかのサブディレクトリ内のいずれかのファイルが変更されたら `make` で再ビルドする:

`{{ag --files-with-matches}} | entr {{make}}`

- 現在のディレクトリ内のいずれかの `.c` ソースファイルが変更されたら `make` で再ビルドとテストをする:

`{{ls *.c}} | entr '{{make && make test}}'`

- `ruby main.rb` を実行する前に、以前に起動した ruby サブプロセスに `SIGTERM` を送る:

`{{ls *.rb}} | entr -r {{ruby main.rb}}`

- 変更されたファイル（`/_`）を引数としてコマンドを実行する:

`{{ls *.sql}} | entr {{psql -f}} /_`

- SQL スクリプトが更新された後に画面をクリア（[c]lear）してクエリを実行する:

`{{echo my.sql}} | entr -cp {{psql -f}} /_`

- ソースファイルが変更されたらプロジェクトを再ビルドし、出力を最初の数行に制限する:

`{{find src/}} | entr -s '{{make | sed 10q}}'`

- Node.js サーバーを起動し自動リロード（[r]eload）する:

`{{ls *.js}} | entr -r {{node app.js}}`
