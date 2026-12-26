# mpicc

> Open MPI wrapper compiler voor C.
> Meer informatie: <https://docs.open-mpi.org/en/main/man-openmpi/man1/ompi-wrapper-compiler.1.html>.

- Compileer een bronbestand naar een objectbestand:

`mpicc -c {{pad/naar/bestand}}.c`

- Koppel een objectbestand en maak een executable:

`mpicc -o {{executable}} {{pad/naar/objectbestand}}.o`

- Compileer en koppel een bronbestand in één commando:

`mpicc -o {{executable}} {{pad/naar/bestand}}.c`
