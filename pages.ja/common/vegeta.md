# vegeta

> HTTP 負荷テスト用のユーティリティおよびライブラリ。
> 参照: `ab`。
> 詳細情報: <https://github.com/tsenart/vegeta#usage-manual>.

- 30秒間の攻撃を開始する:

`echo "{{GET https://example.com}}" | vegeta attack -duration=30s`

- 自己署名 HTTPS 証明書を持つサーバーに対して攻撃を開始する:

`echo "{{GET https://example.com}}" | vegeta attack -insecure -duration={{30s}}`

- 1秒あたり10リクエストのレートで攻撃を開始する:

`echo "{{GET https://example.com}}" | vegeta attack -duration={{30s}} -rate=10`

- 攻撃を開始し、レポートを表示する:

`echo "{{GET https://example.com}}" | vegeta attack -duration={{30s}} | vegeta report`

- 攻撃を開始し、結果をグラフにプロットする（時間に対するレイテンシ）:

`echo "{{GET https://example.com}}" | vegeta attack -duration={{30s}} | vegeta plot >{{path/to/results.html}}`

- ファイル内の複数の URL に対して攻撃を開始する:

`vegeta attack -duration={{30s}} -targets={{requests.txt}} | vegeta report`
