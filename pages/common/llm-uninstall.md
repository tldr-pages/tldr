# llm uninstall

> Uninstall Python packages from the same environment as LLM, typically to remove plugins.
> More information: <https://llm.datasette.io/en/stable/help.html#llm-uninstall-help>.

- Uninstall a plugin:

`llm uninstall {{plugin_name}}`

- Uninstall multiple packages:

`llm uninstall {{package1 package2 ...}}`

- Uninstall a plugin without asking for confirmation:

`llm uninstall {{[-y|--yes]}} {{plugin_name}}`

- Display help:

`llm uninstall --help`
