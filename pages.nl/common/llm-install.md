# llm install

> Installeer Python-pakketten in dezelfde omgeving als LLM, meestal om plugins toe te voegen.
> Meer informatie: <https://llm.datasette.io/en/stable/help.html#llm-install-help>.

- Installeer een plugin vanuit PyPI:

`llm install {{pluginnaam}}`

- Werk een plugin bij naar de nieuwste versie:

`llm install {{[-U|--upgrade]}} {{pluginnaam}}`

- Installeer een lokale plugin in bewerkbare modus:

`llm install {{[-e|--editable]}} {{pad/naar/plugin_map}}`

- Installeer een plugin opnieuw, ook als deze al up-to-date is:

`llm install --force-reinstall {{pluginnaam}}`

- Neem pre-releaseversies mee bij het installeren van een plugin:

`llm install --pre {{pluginnaam}}`
