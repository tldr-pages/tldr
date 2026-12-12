# tlmgr key

> Beheer GPG-sleutels die worden gebruikt om TeX Live-databases te verifiëren.
> Meer informatie: <https://www.tug.org/texlive/doc/tlmgr.html#key>.

- Toon alle sleutels voor TeX Live:

`tlmgr key list`

- Voeg een sleutel toe vanuit een specifiek bestand:

`sudo tlmgr key add {{pad/naar/sleutel.gpg}}`

- Voeg een sleutel toe vanuit `stdin`:

`cat {{pad/naar/sleutel.gpg}} | sudo tlmgr key add -`

- Verwijder een specifieke sleutel op basis van zijn ID:

`sudo tlmgr key remove {{sleutel_id}}`
