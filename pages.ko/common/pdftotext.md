# pdftotext

> PDF 파일을 일반 텍스트 형식으로 변환.
> 더 많은 정보: <https://www.xpdfreader.com/pdftotext-man.html>.

- `파일.pdf`를 일반 텍스트로 변환하고 `stdout`에 출력:

`pdftotext {{경로/대상/파일.pdf}} -`

- `파일.pdf`를 일반 텍스트로 변환하고 `파일.txt`로 저장:

`pdftotext {{경로/대상/파일.pdf}}`

- `파일.pdf`를 일반 텍스트로 변환하고 레이아웃 유지:

`pdftotext -layout {{경로/대상/파일.pdf}}`

- `입력.pdf`를 일반 텍스트로 변환하고 `출력.txt`로 저장:

`pdftotext {{경로/대상/입력.pdf}} {{경로/대상/출력.txt}}`

- `입력.pdf`의 2, 3, 4 페이지를 일반 텍스트로 변환하고 `출력.txt`로 저장:

`pdftotext -f 2 -l 4 {{경로/대상/입력.pdf}} {{경로/대상/출력.txt}}`
