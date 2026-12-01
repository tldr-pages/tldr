# mods

> パイプライン向けに作られた、コマンドライン用 AI。
> 詳細情報: <https://github.com/charmbracelet/mods#usage>.

- 一般的な質問をする:

`mods "{{write me a poem about platypuses}}"`

- `$EDITOR` で設定を開く:

`mods --settings`

- Markdown 形式で、コードへのコメントを求める:

`mods <{{path/to/file}} {{[-f|--format]}} "{{what are your thoughts on improving this code?}}"`

- Markdown 形式で、ドキュメントへの助けを求める:

`mods <{{README.md}} {{[-f|--format]}} "{{write a new section to this readme for a feature that sends you a free rabbit if you hit r}}"`

- Markdown 形式で、動画を整理する:

`ls {{path/to/videos}} | mods {{[-f|--format]}} "{{organize these by decade and summarize}}"`

- 生の HTML を読み取り、Markdown 形式で内容を要約する:

`curl "{{https://api.open-meteo.com/v1/forecast?latitude=29.00&longitude=-90.00&current_weather=true&hourly=temperature_2m,relativehumidity_2m,windspeed_10m}}" | mods {{[-f|--format]}} "{{summarize this weather data for a human}}"`

- ヘルプを表示する:

`mods --help`
