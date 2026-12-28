# kubectl certificate

> Beheer certificaatondertekeningsverzoeken.
> Meer informatie: <https://kubernetes.io/docs/reference/kubectl/generated/kubectl_certificate/>.

- Keur een certificaatondertekeningsverzoek goed via de naam:

`kubectl certificate approve {{csr_naam}}`

- Wijs een certificaatondertekeningsverzoek af via de naam:

`kubectl certificate deny {{csr_naam}}`

- Keur een certificaatondertekeningsverzoek goed dat in een manifestbestand is gedefinieerd:

`kubectl certificate approve --filename {{pad/naar/csr.yaml}}`

- Wijs een certificaatondertekeningsverzoek af dat in een manifestbestand is gedefinieerd:

`kubectl certificate deny --filename {{pad/naar/csr.yaml}}`

- Forceer heropname van een certificaatondertekeningsverzoek dat eerder is afgewezen:

`kubectl certificate approve --force {{csr_naam}}`
