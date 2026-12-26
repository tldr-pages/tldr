# bcftools index

> Indexeer met bgzip gecomprimeerde VCF- en BCF-bestanden voor snelle willekeurige toegang.
> Zie ook: `bcftools`.
> Meer informatie: <https://samtools.github.io/bcftools/bcftools.html#index>.

- Maak een CSI-index (`.csi`) aan voor een gecomprimeerd VCF- of BCF-bestand:

`bcftools index {{pad/naar/invoer.vcf.gz}}`

- Maak een TBI-index (`.tbi`) aan voor een gecomprimeerd VCF-bestand:

`bcftools index {{[-t|--tbi]}} {{pad/naar/invoer.vcf.gz}}`

- Overschrijf een bestaande index:

`bcftools index {{[-f|--force]}} {{pad/naar/invoer.vcf.gz}}`

- Schrijf de index naar een specifiek bestand:

`bcftools index {{[-o|--output]}} {{pad/naar/index.csi}} {{pad/naar/invoer.vcf.gz}}`

- Toon het aantal records per contig met een bestaande index:

`bcftools index {{[-s|--stats]}} {{pad/naar/invoer.vcf.gz}}`

- Toon het totale aantal records met een bestaande index:

`bcftools index {{[-n|--nrecords]}} {{pad/naar/invoer.vcf.gz}}`
