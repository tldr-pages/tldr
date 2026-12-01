# gum

> 華やかなシェルスクリプトを作る。
> 参照: `whiptail`, `dialog`。
> 詳細情報: <https://github.com/charmbracelet/gum#tutorial>。

- 対話的に特定の選択肢を選んで `stdout` に出力する:

`gum choose {{"option1" "option2" ...}}`

- 特定のプレースホルダでユーザーに文字列入力を促す対話プロンプトを開く:

`gum input --placeholder "{{value}}"`

- 対話的な確認プロンプトを開き、`<0>` または `<1>` で終了する:

`gum confirm "{{Continue?}}" --default=false --affirmative "{{Yes}}" --negative "{{No}}" {{&& echo "Yes selected" || echo "No selected"}}`

- コマンドの実行中にテキスト付きのスピナーを表示する:

`gum spin {{[-s|--spinner]}} {{dot|line|minidot|jump|pulse|points|globe|moon|monkey|meter|hamburger}} --title "{{loading...}}" {{command}}`

- 絵文字を含むようにテキストをフォーマットする:

`gum format {{[-t|--type]}} {{emoji}} "{{:smile: :heart: hello}}"`

- 複数行のテキスト入力を対話的に促し、入力をファイルに書き込む:

`gum write >{{path/to/file}}`
