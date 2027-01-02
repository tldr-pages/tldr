# llm embed-multi

> Embed multiple items in a collection for similarity searches.
> For CSV, TSV, and SQL input, the first column supplies the item ID. The remaining columns form the text to embed.
> More information: <https://llm.datasette.io/en/stable/help.html#llm-embed-multi-help>.

- Create a collection from a CSV file with a header row using a specific embedding [m]odel:

`llm embed-multi {{collection_name}} {{path/to/file.csv}} {{[-m|--model]}} {{model_name}}`

- Add TSV rows from `stdin` to an existing collection and store the original text:

`llm embed-multi {{collection_name}} - --format tsv --store`

- Embed Markdown files from a directory and prefix their IDs to avoid name conflicts:

`llm embed-multi {{collection_name}} --files {{path/to/directory}} "{{*.md}}" --prefix {{docs/}}`

- Embed rows selected from a separate SQLite database:

`llm embed-multi {{collection_name}} --attach {{blog}} {{path/to/blog.db}} --sql "{{SELECT id, title, body FROM blog.posts}}"`
