# mpicc

> Involucro Open MPI per il compilatore di C.
> Maggiori informazioni: <https://docs.open-mpi.org/en/main/man-openmpi/man1/ompi-wrapper-compiler.1.html>.

- Compila un file sorgente in un file oggetto:

`mpicc -c {{percorso/del/file}}.c`

- Linka un file oggetto file e genera un eseguibile:

`mpicc -o {{executable}} {{percorso/del/file}}.o`

- Linka e compila i file sorgente in un solo commando:

`mpicc -o {{executable}} {{percorso/del/file}}.c`
