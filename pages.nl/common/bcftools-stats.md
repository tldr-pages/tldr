# bcftools stats

> Genereer statistieken uit VCF- en BCF-bestanden, die kunnen worden geplot met `plot-vcfstats`.
> Zie ook: `bcftools`.
> Meer informatie: <https://samtools.github.io/bcftools/bcftools.html#stats>.

- Genereer statistieken voor een bestand en sla ze op:

`bcftools stats {{pad/naar/invoer.vcf.gz}} > {{pad/naar/statistieken.txt}}`

- Toon de samenvattende cijfers (monsters, records, SNP's, indels, enz.):

`bcftools stats {{pad/naar/invoer.vcf.gz}} | grep '^SN'`

- Neem statistieken per monster op voor alle monsters:

`bcftools stats {{[-s|--samples]}} - {{pad/naar/invoer.vcf.gz}} > {{pad/naar/statistieken.txt}}`

- Vergelijk twee geïndexeerde bestanden en rapporteer statistieken voor gedeelde en unieke sites:

`bcftools stats {{pad/naar/a.vcf.gz}} {{pad/naar/b.vcf.gz}} > {{pad/naar/statistieken.txt}}`

- Genereer alleen statistieken voor sites waarvan de kolom `FILTER` de waarde `PASS` heeft:

`bcftools stats {{[-f|--apply-filters]}} PASS {{pad/naar/invoer.vcf.gz}} > {{pad/naar/statistieken.txt}}`

- Genereer statistieken met een referentiegenoom om de indel-context te rapporteren:

`bcftools stats {{[-F|--fasta-ref]}} {{pad/naar/referentie.fa}} {{pad/naar/invoer.vcf.gz}} > {{pad/naar/statistieken.txt}}`

- Plot de statistieken naar een map met grafieken:

`plot-vcfstats {{[-p|--prefix]}} {{pad/naar/uitvoermap}} {{pad/naar/statistieken.txt}}`
