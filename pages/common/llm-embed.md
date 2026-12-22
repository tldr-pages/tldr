# llm embed

> Generate an embedding for text or a file, then print it or store it in a collection.
> More information: <https://llm.datasette.io/en/stable/help.html#llm-embed-help>.

- Embed a piece of text and print the embedding as JSON:

`llm embed {{[-c|--content]}} "{{text}}"`

- Embed text using a specific embedding [m]odel:

`llm embed {{[-m|--model]}} {{3-small}} {{[-c|--content]}} "{{text}}"`

- Embed text and store it in a collection under an ID:

`llm embed {{collection_name}} {{item_id}} {{[-c|--content]}} "{{text}}"`

- Embed the contents of a file and store it in a collection:

`llm embed {{collection_name}} {{item_id}} {{[-i|--input]}} {{path/to/file}}`

- Store the original text alongside its embedding:

`llm embed {{collection_name}} {{item_id}} {{[-c|--content]}} "{{text}}" --store`

- Attach JSON metadata to a stored embedding:

`llm embed {{collection_name}} {{item_id}} {{[-c|--content]}} "{{text}}" --metadata {{'{"source": "notes"}'}}`

- Print the embedding in a specific [f]ormat:

`llm embed {{[-c|--content]}} "{{text}}" {{[-f|--format]}} {{json|blob|base64|hex}}`
