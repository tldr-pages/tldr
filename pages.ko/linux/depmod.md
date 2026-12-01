# depmod

> Linux 커널 모듈의 `modules.dep` 및 매핑 파일을 생성.
> 관련 항목: `modprobe`.
> 더 많은 정보: <https://manned.org/depmod>.

- 현재 커널의 의존성 및 매핑 파일 생성:

`sudo depmod`

- 지정한 디렉터리에 의존성 및 매핑 파일 생성:

`sudo depmod {{[-o|--outdir]}} {{경로/대상/디렉터리}}`

- 지정한 커널 버전의 의존성 및 매핑 파일 생성:

`sudo depmod {{커널_버전}}`

- 모든 모듈 대신 지정한 모듈만 검사하여 의존성 및 매핑 정보 생성:

`sudo depmod {{커널_버전}} /{{경로/대상/모듈.ko}}`

- 대체 루트 파일 시스템 디렉터리 사용:

`sudo depmod {{[-b|--basedir]}} {{경로/대상/루트_디렉터리}}`

- 파일에 저장하지 않고 의존성 정보를 `stdout`으로 출력:

`depmod {{[-n|--dry-run]}}`
