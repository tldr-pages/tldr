# mpicc

> Open MPI C 래퍼 컴파일러.
> 더 많은 정보: <https://docs.open-mpi.org/en/main/man-openmpi/man1/ompi-wrapper-compiler.1.html>.

- 소스 코드 파일을 개체 파일로 컴파일:

`mpicc -c {{경로/대상/파일}}.c`

- 개체 파일을 링크하여 실행 파일 생성:

`mpicc -o {{실행_파일}} {{경로/대상/개체_파일}}.o`

- 소스 코드를 컴파일하고 링크를 한 번에 수행:

`mpicc -o {{실행_파일}} {{경로/대상/파일}}.c`
