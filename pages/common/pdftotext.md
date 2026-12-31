# pdftotext

> Convert PDF files to plain text format.
> More information: <https://www.xpdfreader.com/pdftotext-man.html>.

- Convert a PDF file to plain text and print it to `stdout`:

`pdftotext {{path/to/file.pdf}} -`

- Convert a PDF file to plain text and save it as a `.txt` file with the same name:

`pdftotext {{path/to/file.pdf}}`

- Convert a PDF file to plain text and preserve the layout:

`pdftotext -layout {{path/to/file.pdf}}`

- Convert a PDF file to plain text and save it to a specific file:

`pdftotext {{path/to/input.pdf}} {{path/to/output.txt}}`

- Convert pages 2, 3, and 4 of a PDF file to plain text and save them to a specific file:

`pdftotext -f 2 -l 4 {{path/to/input.pdf}} {{path/to/output.txt}}`
