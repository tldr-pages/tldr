# gum

> 華やかなシェルスクリプトを作る。
> 参照: `whiptail`、`dialog`。
> 詳細情報: <https://github.com/charmbracelet/gum#tutorial>。

- 特定の選択肢を対話的に選んで `stdout` に表示する:

`gum choose {{"option1" "option2" ...}}`

- 特定のプレースホルダ付きで、ユーザーが文字列を入力する対話プロンプトを開く:

`gum input --placeholder "{{value}}"`

- 対話的な確認プロンプトを開き、`<0>` または `<1>` で終了する:

`gum confirm "{{Continue?}}" --default=false --affirmative "{{Yes}}" --negative "{{No}}" {{&& echo "Yes selected" || echo "No selected"}}`

- コマンドの実行中に、テキスト付きのスピナーを表示する:

`gum spin {{[-s|--spinner]}} {{dot|line|minidot|jump|pulse|points|globe|moon|monkey|meter|hamburger}} --title "{{loading...}}" {{command}}`

- 絵文字を含むようにテキストを整形する:

`gum format {{[-t|--type]}} {{emoji}} "{{:smile: :heart: hello}}"`

- 複数行テキストの入力を対話的に求め、入力をファイルに書き込む:

`gum write >{{path/to/file}}`
