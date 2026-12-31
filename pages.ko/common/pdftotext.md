# pdftotext

> PDF 파일을 일반 텍스트 형식으로 변환.
> 더 많은 정보: <https://www.xpdfreader.com/pdftotext-man.html>.

- PDF 파일을 일반 텍스트로 변환하고 `stdout`에 출력:

`pdftotext {{경로/대상/파일.pdf}} -`

- PDF 파일을 일반 텍스트로 변환하고 같은 이름의 `.txt` 파일로 저장:

`pdftotext {{경로/대상/파일.pdf}}`

- PDF 파일을 일반 텍스트로 변환하고 레이아웃 유지:

`pdftotext -layout {{경로/대상/파일.pdf}}`

- PDF 파일을 일반 텍스트로 변환하고 특정 파일에 저장:

`pdftotext {{경로/대상/입력.pdf}} {{경로/대상/출력.txt}}`

- PDF 파일의 2, 3, 4 페이지를 일반 텍스트로 변환하고 특정 파일에 저장:

`pdftotext -f 2 -l 4 {{경로/대상/입력.pdf}} {{경로/대상/출력.txt}}`
