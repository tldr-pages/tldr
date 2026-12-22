# llm collections

> View and manage collections of embeddings.
> More information: <https://llm.datasette.io/en/stable/help.html#llm-collections-help>.

- List all collections:

`llm collections`

- List all collections as JSON:

`llm collections list --json`

- Delete a collection:

`llm collections delete {{collection_name}}`

- Print the path to the embeddings database:

`llm collections path`

- List collections in a specific embeddings [d]atabase:

`llm collections list {{[-d|--database]}} {{path/to/embeddings.db}}`
