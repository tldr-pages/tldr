# kpsewhich

> Standalone path lookup and expansion utility for the Kpathsea library used in TeX distributions.
> More information: <https://manned.org/kpsewhich>.

- Search for a TeX file and print its path:

`kpsewhich {{article.cls}}`

- Print all matching files instead of stopping at the first match:

`kpsewhich --all {{texmf.cnf}}`

- Search for a file using a specific format type:

`kpsewhich --format {{bib}} {{filename}}`

- Search for a file as if invoked by a specific TeX program:

`kpsewhich --progname {{pdflatex}} {{filename}}`

- Print the value of a Kpathsea configuration or environment variable:

`kpsewhich --var-value {{TEXMFHOME}}`

- Display the search path for a specific file type:

`kpsewhich --show-path {{tex}}`

- Display help:

`kpsewhich --help`

- Display version:

`kpsewhich --version`
