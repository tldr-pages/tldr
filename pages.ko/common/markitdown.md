# markitdown

> 다양한 파일(PDF, Office 문서, 이미지, 오디오)을 Markdown으로 변환합니다.
> 더 많은 정보: <https://github.com/microsoft/markitdown>.

- 파일을 변환하여 `stdout`으로 출력:

`markitdown {{경로/대상/파일.pdf}}`

- 결과를 지정한 파일로 저장:

`markitdown {{경로/대상/파일.pdf}} {{[-o|--output]}} {{경로/대상/출력.md}}`

- 문서에 포함된 base64 이미지를 잘라내지 않고 그대로 유지 (DOCX, HTML 등):

`markitdown --keep-data-uris {{경로/대상/파일.docx}}`

- Azure Document Intelligence를 사용하여 파일 변환:

`markitdown {{경로/대상/파일.pdf}} {{[-d|--use-docintel]}} {{[-e|--endpoint]}} {{endpoint_url}}`

- 도움말 표시:

`markitdown {{[-h|--help]}}`
