# cs complete-dep

> Zoek naar bibliotheken zonder dit rechtstreeks op het web te doen.
> Meer informatie: <https://get-coursier.io/docs/cli-complete>.

- Toon welke artefacten zijn gepubliceerd onder een specifieke Maven-groepsidentificatie:

`cs complete-dep {{groep_id}}`

- Toon gepubliceerde bibliotheekversies onder een specifieke Maven-groepsidentificatie en artefactidentificatie:

`cs complete-dep {{groep_id}}:{{artefact_id}}`

- Toon welke artefacten zijn gepubliceerd onder een bepaalde Maven-groupId door te zoeken in ivy2local:

`cs complete-dep {{groep_id}} --repository ivy2local`

- Toon gepubliceerde artefacten onder een Maven-groepsidentificatie door te zoeken in een specifieke repository met inloggegevens:

`cs complete-dep {{groep_id}}:{{artefact_id}} --repository {{repository_url}} --credentials {{gebruiker}}:{{wachtwoord}}`
