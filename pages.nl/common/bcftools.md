# bcftools

> Tools voor het bewerken van VCF- en BCF-bestanden.
> Meer informatie: <https://samtools.github.io/bcftools/bcftools.html>.

- Bekijk een BCF-bestand en converteer het naar [v]CF op `stdout`:

`bcftools view {{pad/naar/invoer.bcf}} {{[-O|--output-type]}} v`

- Sorteer de varianten van een VCF-bestand op chromosoom en positie, schrijf naar een [b]CF-bestand en indexeer de gesorteerde uitvoer:

`bcftools sort {{pad/naar/invoer.vcf.gz}} {{[-O|--output-type]}} b {{[-o|--output]}} {{pad/naar/gesorteerd.bcf}} {{[-W|--write-index]}}`

- Voeg gesorteerde VCF-bestanden met dezelfde monsters samen tot [z]ipped VCF op `stdout`:

`bcftools concat {{pad/naar/chr1.vcf.gz pad/naar/chr2.vcf.gz ...}} {{[-O|--output-type]}} z`

- Filter op varianten van lage kwaliteit en annoteer ze met de tag "LowQual" in de kolom FILTER:

`bcftools filter {{[-e|--exclude]}} 'QUAL<20' {{[-s|--soft-filter]}} LowQual {{pad/naar/invoer.vcf.gz}}`

- Voeg geannoteerde kolommen uit een tabix-geïndexeerde tabel toe op `stdout`:

`bcftools annotate {{[-a|--annotations]}} {{pad/naar/annotaties.tsv.gz}} {{[-c|--columns]}} CHROM,POS,REF,ALT,INFO/AF {{pad/naar/invoer.vcf.gz}}`

- Geef de [i]nter[sec]tie van varianten tussen VCF-bestanden weer met 4 threads:

`bcftools isec {{pad/naar/a.vcf.gz pad/naar/b.vcf.gz ...}} --threads 4 {{[-o|--output]}} {{pad/naar/doorsnede.vcf}}`

- Voeg niet-overlappende monsters uit VCF-bestanden zonder indexen samen op `stdout`:

`bcftools merge {{pad/naar/cohort1.vcf.gz}} {{pad/naar/cohort2.vcf.gz}} --no-index`

- Maak een index aan voor een met bgzip gecomprimeerd VCF-bestand:

`bcftools index {{pad/naar/invoer.vcf.gz}}`
