# uvicorn

> 非同期プロジェクト向けの Python ASGI HTTP サーバー。
> 詳細情報: <https://www.uvicorn.org/settings/>。

- Python Web アプリを実行する:

`uvicorn {{import.path:app_object}}`

- localhost のポート 8080 で待ち受ける:

`uvicorn --host localhost --port 8080 {{import.path:app_object}}`

- ライブリロードを有効にする:

`uvicorn --reload {{import.path:app_object}}`

- リクエスト処理に4つのワーカープロセスを使う:

`uvicorn --workers 4 {{import.path:app_object}}`

- HTTPS でアプリを実行する:

`uvicorn --ssl-certfile {{cert.pem}} --ssl-keyfile {{key.pem}} {{import.path:app_object}}`
