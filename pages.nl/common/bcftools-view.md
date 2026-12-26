# bcftools view

> Bekijk, selecteer, filter en converteer VCF- en BCF-bestanden.
> Zie ook: `bcftools`, `bcftools query`.
> Meer informatie: <https://samtools.github.io/bcftools/bcftools.html#view>.

- Toon een VCF- of BCF-bestand zonder koptekst:

`bcftools view {{[-H|--no-header]}} {{pad/naar/invoer.vcf.gz}}`

- Toon alleen de koptekst van een bestand:

`bcftools view {{[-h|--header-only]}} {{pad/naar/invoer.vcf.gz}}`

- Converteer een VCF-bestand naar een gecomprimeerd BCF-bestand:

`bcftools view {{pad/naar/invoer.vcf}} {{[-O|--output-type]}} b {{[-o|--output]}} {{pad/naar/uitvoer.bcf}}`

- Haal varianten in een specifieke regio uit een geïndexeerd bestand:

`bcftools view {{[-r|--regions]}} {{chr1:10000-20000}} {{pad/naar/invoer.vcf.gz}}`

- Behoud alleen specifieke monsters:

`bcftools view {{[-s|--samples]}} {{monster1,monster2,...}} {{pad/naar/invoer.vcf.gz}}`

- Behoud alleen sites die SNP's bevatten:

`bcftools view {{[-v|--types]}} snps {{pad/naar/invoer.vcf.gz}}`

- Behoud alleen sites die overeenkomen met een expressie:

`bcftools view {{[-i|--include]}} '{{QUAL>=30 && INFO/DP>10}}' {{pad/naar/invoer.vcf.gz}}`

- Behoud alleen biallelische sites en schrijf een gecomprimeerd VCF-bestand:

`bcftools view {{[-m|--min-alleles]}} 2 {{[-M|--max-alleles]}} 2 {{pad/naar/invoer.vcf.gz}} {{[-O|--output-type]}} z {{[-o|--output]}} {{pad/naar/uitvoer.vcf.gz}}`
