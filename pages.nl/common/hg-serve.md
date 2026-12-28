# hg serve

> Start een zelfstandige Mercurial-webserver om repositories te bekijken.
> Meer informatie: <https://www.mercurial-scm.org/help/commands/serve>.

- Start een webserverinstantie:

`hg serve`

- Start een webserverinstantie op de opgegeven poort:

`hg serve {{[-p|--port]}} {{poort}}`

- Start een webserverinstantie op het opgegeven luisteradres:

`hg serve {{[-a|--address]}} {{adres}}`

- Start een webserverinstantie met een specifieke identificatie:

`hg serve {{[-n|--name]}} {{naam}}`

- Start een webserverinstantie met het opgegeven thema (zie de templatesmap):

`hg serve --style {{stijl}}`

- Start een webserverinstantie met de opgegeven SSL-certificaatbundel:

`hg serve --certificate {{pad/naar/certificaat}}`
