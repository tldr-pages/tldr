# ffuf

> Go で書かれた高速な Web ファザー。
> `FUZZ` キーワードがプレースホルダーとして使われる。`ffuf` は `FUZZ` という単語をワードリスト内のすべての単語に置き換えて URL にアクセスしようとする。
> 詳細情報: <https://github.com/ffuf/ffuf#usage>.

- カラー出力 [c] とワードリスト [w] とターゲット URL [u] を指定してディレクトリを列挙する:

`ffuf -c -w {{path/to/wordlist.txt}} -u {{https://example.com/FUZZ}}`

- キーワードの位置を変えてサブドメインの Web サーバーを列挙する:

`ffuf -w {{path/to/subdomains.txt}} -u {{https://FUZZ.example.com}}`

- 指定したスレッド数 [t]（デフォルト: 40）でファジングし、トラフィックをプロキシ [x] し、出力をファイルに保存 [o] する:

`ffuf -o -w {{path/to/wordlist.txt}} -u {{https://example.com/FUZZ}} -t {{500}} -x {{http://127.0.0.1:8080}}`

- 特定のヘッダー [H]（"Name: Value"）をファジングし、HTTP ステータスコード [c] に一致させる:

`ffuf -w {{path/to/wordlist.txt}} -u {{https://example.com}} -H "{{Host: FUZZ}}" -mc {{200}}`

- 指定した HTTP メソッドとデータ [d] でファジングし、特定のステータスコード [c] とレスポンスサイズ [s] を除外 [f] する:

`ffuf -w {{path/to/postdata.txt}} -X {{POST}} -d "{{username=admin\&password=FUZZ}}" -u {{https://example.com/login.php}} -fc {{302,401-499}} -fs {{1234}}`

- 異なるモードで複数のワードリストを使い複数位置をファジングし、誤検出を減らす自動キャリブレーション [a]uto [c]alibration を使う:

`ffuf -w {{path/to/keys:KEY}} -w {{path/to/values:VALUE}} -mode {{pitchfork|clusterbomb}} -u {{https://example.com/id?KEY=VALUE}} -ac`

- HTTP MITM プロキシ [x]（Burp Suite や `mitmproxy` など）経由でリクエストをプロキシする:

`ffuf -w {{path/to/wordlist}} -x {{http://127.0.0.1:8080}} -u {{https://example.com/FUZZ}}`
