# mkdir

> Erstelle Verzeichnisse und lege deren Berechtigungen fest.
> Weitere Informationen: <https://www.gnu.org/software/coreutils/manual/html_node/mkdir-invocation.html>.

- Erstelle bestimmte Verzeichnisse:

`mkdir {{pfad/zu/verzeichnis1 pfad/zu/verzeichnis2 ...}}`

- Erstelle bestimmte Verzeichnisse und bei Bedarf deren übergeordnete Verzeichnisse:

`mkdir {{[-p|--parents]}} {{pfad/zu/verzeichnis1 pfad/zu/verzeichnis2 ...}}`

- Erstelle Verzeichnisse mit bestimmten Berechtigungen:

`mkdir {{[-m|--mode]}} {{u=rwx,g=rw,o=r}} {{pfad/zu/verzeichnis1 pfad/zu/verzeichnis2 ...}}`

- Erstelle mehrere verschachtelte Verzeichnisse rekursiv:

`mkdir {{[-p|--parents]}} {{pfad/zu/{a,b}/{x,y,z}/{h,i,j}}}`
