# gunicorn

> Python WSGI HTTP サーバー。
> 詳細情報: <https://manned.org/gunicorn>。

- Python Web アプリを実行する:

`gunicorn {{import.path:app_object}}`

- localhost のポート 8080 で待ち受ける:

`gunicorn {{[-b|--bind]}} localhost:8080 {{import.path:app_object}}`

- ライブリロードを有効にする:

`gunicorn --reload {{import.path:app_object}}`

- リクエスト処理に4つのワーカープロセスを使う:

`gunicorn {{[-w|--workers]}} 4 {{import.path:app_object}}`

- リクエスト処理に4つのワーカースレッドを使う:

`gunicorn --threads 4 {{import.path:app_object}}`

- HTTPS でアプリを実行する:

`gunicorn --certfile {{cert.pem}} --keyfile {{key.pem}} {{import.path:app_object}}`
