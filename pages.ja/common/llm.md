# llm

> リモート API や、自分のマシンにインストールして実行できるモデルを通じて、大規模言語モデル（LLM）と対話する。
> 詳細情報: <https://llm.datasette.io/en/stable/help.html>。

- OpenAI API キーを設定する:

`llm keys set openai`

- プロンプトを実行する:

`llm "{{Ten fun names for a pet pelican}}"`

- ファイルに対してシステムプロンプトを実行する:

`cat {{path/to/file.py}} | llm {{[-s|--system]}} "{{Explain this code}}"`

- PyPI から LLM と同じ環境にパッケージをインストールする:

`llm install {{package1 package2 ...}}`

- モデルをダウンロードし、そのモデルでプロンプトを実行する:

`llm {{[-m|--model]}} {{orca-mini-3b-gguf2-q4_0}} "{{What is the capital of France?}}"`

- システムプロンプトを作成し、テンプレート名で保存する:

`llm {{[-s|--system]}} '{{You are a sentient cheesecake}}' --save {{sentient_cheesecake}}`

- 特定のテンプレートを使って特定のモデルと対話チャットをする:

`llm chat {{[-m|--model]}} {{chatgpt}} {{[-t|--template]}} {{sentient_cheesecake}}`
