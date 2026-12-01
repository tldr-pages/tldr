# dirsearch

> Web パススキャナー。
> 詳細情報: <https://github.com/maurosoria/dirsearch#options>。

- 一般的な拡張子で Web サーバーの一般的なパスをスキャンする:

`dirsearch {{[-u|--url]}} {{url}} --extensions-list`

- 指定したファイル拡張子で Web サーバーのリストの一般的なパスをスキャンする:

`dirsearch {{[-l|--url-list]}} {{path/to/url-list.txt}} {{[-e|--extensions]}} {{php,jsp,aspx,...}}`

- 一般的な拡張子で Web サーバーのユーザー定義パスをスキャンする:

`dirsearch {{[-u|--url]}} {{url}} --extensions-list {{[-w|--wordlists]}} {{path/to/url-paths1.txt,path/to/url-paths2.txt,...}}`

- クッキーを使って Web サーバーをスキャンする:

`dirsearch {{[-u|--url]}} {{url}} {{[-e|--extensions]}} {{php}} --cookie {{cookie}}`

- `HEAD` HTTP メソッドを使って Web サーバーをスキャンする:

`dirsearch {{[-u|--url]}} {{url}} {{[-e|--extensions]}} {{php}} {{[-m|--http-method]}} {{HEAD}}`

- 結果を `.json` ファイルに保存しながら Web サーバーをスキャンする:

`dirsearch {{[-u|--url]}} {{url}} {{[-e|--extensions]}} {{php}} --json-report {{path/to/report.json}}`
