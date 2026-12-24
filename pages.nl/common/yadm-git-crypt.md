# yadm git-crypt

> Git Crypt maakt transparante versleuteling en ontsleuteling van bestanden in een Git-repository mogelijk.
> Meer informatie: <https://github.com/AGWA/git-crypt>.

- Initialiseer de repository voor gebruik van Git Crypt:

`yadm git-crypt init`

- Deel de repository met behulp van GPG:

`yadm git-crypt add-gpg-user {{gebruikers_id}}`

- Ontgrendel versleutelde bestanden na het klonen van een repository ermee:

`yadm git-crypt unlock`

- Exporteer een symmetrische geheime sleutel:

`yadm git-crypt export-key {{pad/naar/sleutelbestand}}`
