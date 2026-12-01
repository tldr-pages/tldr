# ollama

> 大規模言語モデルのランナー。
> 利用可能なモデルの一覧は <https://ollama.com/library> を参照。
> 詳細情報: <https://docs.ollama.com/cli>。

- 他のコマンドの実行に必要なデーモンを開始する:

`ollama serve`

- モデルを実行してチャットする（ダウンロードされていない場合は自動でダウンロードする）:

`ollama run {{model}}`

- シングルプロンプトでモデルを実行し、思考をオフにする:

`ollama run {{model}} --think=false "{{prompt}}"`

- ダウンロード済みモデルを一覧表示する:

`ollama {{[ls|list]}}`

- 特定のモデルを取得する:

`ollama pull {{model}}`

- 実行中のモデルを一覧表示する:

`ollama ps`

- モデルを削除する:

`ollama rm {{model}}`

- `Modelfile` からモデルを作成する:

`ollama create {{new_model_name}} {{[-f|--file]}} {{path/to/Modelfile}}`
