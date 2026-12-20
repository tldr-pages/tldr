# llm similar

> Find the most similar items in an embeddings collection using cosine similarity.
> More information: <https://llm.datasette.io/en/stable/help.html#llm-similar-help>.

- Find items in a collection similar to a piece of text:

`llm similar {{collection_name}} {{[-c|--content]}} "{{text}}"`

- Find items similar to an item already stored in the collection:

`llm similar {{collection_name}} {{item_id}}`

- Find items similar to the contents of a file:

`llm similar {{collection_name}} {{[-i|--input]}} {{path/to/file}}`

- Return a specific [n]umber of results:

`llm similar {{collection_name}} {{[-n|--number]}} {{5}} {{[-c|--content]}} "{{text}}"`

- Output results in [p]lain text instead of JSON:

`llm similar {{collection_name}} {{[-p|--plain]}} {{[-c|--content]}} "{{text}}"`

- Only return items whose IDs start with a prefix:

`llm similar {{collection_name}} --prefix {{prefix}} {{[-c|--content]}} "{{text}}"`

- Use a specific embeddings [d]atabase:

`llm similar {{collection_name}} {{[-d|--database]}} {{path/to/embeddings.db}} {{[-c|--content]}} "{{text}}"`
