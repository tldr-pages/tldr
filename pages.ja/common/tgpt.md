# tgpt

> API キーなしで AI チャットボットと話す。
> 利用可能なプロバイダ: `openai`、`opengpts`、`koboldai`、`phind`、`llama2`、`blackboxai`。
> 詳細情報: <https://github.com/aandrew-me/tgpt>。

- デフォルトのプロバイダ（GPT-3.5-turbo）とチャットする:

`tgpt "{{prompt}}"`

- 複数行の対話モードを開始する:

`tgpt {{[-m|--multiline]}}`

- 画像を生成して現在のディレクトリに保存する:

`tgpt {{[-img|--image]}} "{{prompt}}"`

- デフォルトのプロバイダ（GPT-3.5-turbo）でコードを生成する:

`tgpt {{[-c|--code]}} "{{prompt}}"`

- 特定のプロバイダと静かに（アニメーションなしで）チャットする:

`tgpt --provider {{openai|opengpts|koboldai|phind|llama2|blackboxai}} {{[-q|--quiet]}} {{[-w|--whole]}} "{{prompt}}"`

- 特定のプロバイダを使ってシェルコマンドを生成し実行する（確認プロンプト付き）:

`tgpt --provider {{llama2}} {{[-s|--shell]}} "{{prompt}}"`

- API キー、モデル、最大応答長、温度、`top_p` を指定してプロンプトする（`openai` プロバイダ使用時に必要）:

`tgpt --provider openai --key "{{api_key}}" --model "{{gpt-3.5-turbo}}" --max-length {{10}} --temperature {{0.7}} --top_p {{0.9}} "{{prompt}}"`

- ファイルを追加の事前プロンプト入力として与える:

`tgpt <{{path/to/file}} --provider {{blackboxai}} "{{prompt}}"`
