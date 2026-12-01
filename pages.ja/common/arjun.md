# arjun

> Web アプリケーションの HTTP パラメーターを発見する。
> 詳細情報: <https://github.com/s0md3v/Arjun/wiki/Usage>。

- URL の GET パラメーターをスキャンする:

`arjun -u {{https://example.com/page.php}}`

- POST メソッドを使ってスキャンする:

`arjun -u {{https://example.com/api}} -m POST`

- 発見したパラメーターを JSON ファイルに保存する:

`arjun -u {{https://example.com}} -o {{path/to/output.json}}`

- カスタムのワードリストを使う:

`arjun -u {{https://example.com}} -w {{path/to/wordlist.txt}}`

- レート制限を避けるため、リクエストの遅延を指定秒数増やす:

`arjun -u {{https://example.com}} -d {{2}}`
