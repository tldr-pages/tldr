# bcftools query

> Haal velden uit VCF- en BCF-bestanden in een door de gebruiker gedefinieerd formaat.
> Zie ook: `bcftools`, `bcftools view`.
> Meer informatie: <https://samtools.github.io/bcftools/bcftools.html#query>.

- Toon het chromosoom, de positie, het referentie-allel en de alternatieve allelen van elke site:

`bcftools query {{[-f|--format]}} '%CHROM\t%POS\t%REF\t%ALT\n' {{pad/naar/invoer.vcf.gz}}`

- Toon het genotype van elk monster op elke site:

`bcftools query {{[-f|--format]}} '%CHROM\t%POS[\t%GT]\n' {{pad/naar/invoer.vcf.gz}}`

- Toon een koptekstregel met de namen van de uitvoerkolommen:

`bcftools query {{[-H|--print-header]}} {{[-f|--format]}} '%CHROM\t%POS[\t%GT]\n' {{pad/naar/invoer.vcf.gz}}`

- Toon de monsternamen in een bestand:

`bcftools query {{[-l|--list-samples]}} {{pad/naar/invoer.vcf.gz}}`

- Toon alleen velden voor sites die overeenkomen met een expressie:

`bcftools query {{[-i|--include]}} '{{INFO/DP>20}}' {{[-f|--format]}} '%CHROM\t%POS\t%INFO/DP\n' {{pad/naar/invoer.vcf.gz}}`

- Toon velden voor specifieke monsters in een specifieke regio van een geïndexeerd bestand:

`bcftools query {{[-r|--regions]}} {{chr1:10000-20000}} {{[-s|--samples]}} {{monster1,monster2,...}} {{[-f|--format]}} '%POS[\t%GT]\n' {{pad/naar/invoer.vcf.gz}}`
