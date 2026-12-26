# bcftools norm

> Lijn indels links uit en normaliseer ze, controleer referentie-allelen en splits of voeg multi-allelische sites samen in VCF- en BCF-bestanden.
> Zie ook: `bcftools`.
> Meer informatie: <https://samtools.github.io/bcftools/bcftools.html#norm>.

- Lijn indels links uit en normaliseer ze tegen een referentiegenoom:

`bcftools norm {{[-f|--fasta-ref]}} {{pad/naar/referentie.fa}} {{pad/naar/invoer.vcf.gz}} {{[-o|--output]}} {{pad/naar/uitvoer.vcf}}`

- Splits multi-allelische sites in meerdere biallelische records:

`bcftools norm {{[-m|--multiallelics]}} -both {{pad/naar/invoer.vcf.gz}}`

- Voeg biallelische records op dezelfde positie samen tot multi-allelische sites, waarbij SNP's en indels gescheiden blijven:

`bcftools norm {{[-m|--multiallelics]}} +both {{pad/naar/invoer.vcf.gz}}`

- Normaliseer indels en sluit sites uit waarvan het referentie-allel niet overeenkomt met het referentiegenoom:

`bcftools norm {{[-f|--fasta-ref]}} {{pad/naar/referentie.fa}} {{[-c|--check-ref]}} x {{pad/naar/invoer.vcf.gz}}`

- Verwijder exacte dubbele records:

`bcftools norm {{[-d|--rm-dup]}} exact {{pad/naar/invoer.vcf.gz}}`

- Splits multi-allelische sites, normaliseer en schrijf een gecomprimeerd VCF-bestand:

`bcftools norm {{[-m|--multiallelics]}} -both {{[-f|--fasta-ref]}} {{pad/naar/referentie.fa}} {{pad/naar/invoer.vcf.gz}} {{[-O|--output-type]}} z {{[-o|--output]}} {{pad/naar/uitvoer.vcf.gz}}`
