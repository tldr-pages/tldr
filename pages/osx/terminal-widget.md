# terminal-widget

> Put Terminal Output on Your Desktop .
> More information: <https://terminalwidget.app/>.

- Put the text "Build Complete" onto widget1 with specified foreground and background colors:

`terminal-widget --target {{widget1}} --text "{{Build complete}}" --fg "{{#EAF6FF}}" --bg "{{#1F2A44}}"'`

- Append some text to a widget named tldr:

`terminal-widget --target {{tldr}} --append "{{3/4}}"`

- Display a random image on widget3:

`terminal-widget --target {{widget3}} --image "{{https://picsum.photos/800/400}}" --fullsize'`

- Display a sparkline chart with some data:

`terminal-widget --target {{widget1}} --chart "{{5 12 8 21 34 55 89}}" --chart-format {{sparkline}}`

- Display a progress circle with the progress as the caption:

`terminal-widget --target {{widget1}} --progress {{72}} --progress-format {{circle}} --chart-bar-style {{glass}} --fg "{{#4a9eff"}} --caption`

- Create a table using csv data:

`terminal-widget --target {{widget1}} --table {{~/status/status.csv}} --grid {{none}} --mode {{dark}}`
