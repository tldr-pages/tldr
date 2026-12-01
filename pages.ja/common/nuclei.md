# nuclei

> シンプルな YAML ベースの DSL を使う、高速でカスタマイズ可能な脆弱性スキャナー。
> 詳細情報: <https://docs.projectdiscovery.io/opensource/nuclei/running>.

- `nuclei` テンプレートを最新のリリース版に更新する（macOS/Linux では `~/nuclei-templates`、Windows では `%USERPROFILE%\nuclei-templates` にダウンロードされる）:

`nuclei {{[-ut|-update-templates]}}`

- 特定のプロトコルタイプで全テンプレートを一覧表示する:

`nuclei -tl {{[-pt|-type]}} {{dns|file|http|headless|tcp|workflow|ssl|websocket|whois|code|javascript}}`

- 特定のターゲット URL/ホストに対して、Wappalyzer の技術検出を使う自動 Web スキャンを実行する:

`nuclei {{[-as|-automatic-scan]}} {{[-u|-target]}} {{example.com}}`

- 特定の深刻度の HTTP プロトコルタイプのテンプレートを実行し、結果を特定のディレクトリ内の Markdown ファイルにエクスポートする:

`nuclei {{[-s|-severity]}} {{high,critical,...}} {{[-pt|-type]}} http {{[-u|-target]}} {{https://example.com}} {{[-me|-markdown-export]}} {{path/to/directory}}`

- カスタムのレート制限、最大バルクサイズ、サイレント出力（検出結果のみ表示）で全テンプレートを実行する:

`nuclei {{[-rl|-rate-limit]}} {{150}} {{[-bs|-bulk-size]}} {{25}} {{[-c|-concurrency]}} {{25}} -silent {{[-u|-target]}} {{https://example.com}}`

- 特定のターゲットに対して、nuclei 同梱の特定のワークフローを実行する:

`nuclei {{[-w|-workflows]}} {{workflows/wordpress-workflow.yaml}} {{[-u|-target]}} {{https://example.com}}`

- 詳細出力を `stderr` に出し、検出された問題/脆弱性をファイルに出力しながら、特定のテンプレートまたはテンプレートのあるディレクトリを1つ以上実行する:

`nuclei {{[-t|-templates]}} {{path/to/nuclei-templates/http}} {{[-u|-target]}} {{https://example.com}} {{[-v|-verbose]}} {{[-o|-output]}} {{path/to/results}}`

- AI プロンプトを使い、ターゲットをスキャンするテンプレートを動的に生成する（`nuclei -auth` で projectdiscovery cloud pdcp API キーの設定が必要）:

`nuclei {{[-u|-target]}} {{https://example.com}} {{[-ai|-prompt]}} "{{find admin login endpoints}}"`
