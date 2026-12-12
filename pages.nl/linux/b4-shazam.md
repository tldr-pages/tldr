# b4 shazam

> Haal patches op uit een public-inbox-archief en pas ze direct toe op de huidige Git-tree.
> Meer informatie: <https://b4.docs.kernel.org/en/latest/maintainer/am-shazam.html>.

- Haal patches op uit een thread en pas ze direct toe op de huidige branch:

`b4 shazam {{bericht_id}}`

- Haal patches op en maak een `FETCH_HEAD` aan om te mergen (zoals een pull request):

`b4 shazam {{[-H|--make-fetch-head]}} {{bericht_id}}`

- Haal patches op en merge automatisch met de begeleidende brief als merge-commitbericht:

`b4 shazam {{[-M|--merge]}} {{bericht_id}}`

- Haal patches op, voeg je `Signed-off-by`- en `Link:`-trailers toe en merge daarna:

`b4 shazam {{[-slM|--add-my-sob --add-link --merge]}} {{bericht_id}}`

- Haal patches op en start waar nodig interactieve conflictoplossing:

`b4 shazam {{[-H|--make-fetch-head]}} --resolve {{bericht_id}}`
