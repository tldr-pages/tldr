# rm

> Usuwa pliki lub foldery.
> Zobacz także: `rmdir`, `trash`.
> Więcej informacji: <https://www.gnu.org/software/coreutils/manual/html_node/rm-invocation.html>.

- Usuń pliki z dowolnej lokalizacji:

`rm {{ścieżka/do/pliku1 ścieżka/do/pliku2 ...}}`

- Interaktywnie usuń kilka plików z pytaniem o potwierdzenie przed każdym usunięciem:

`rm {{[-i|--interactive]}} {{plik(i)}}`

- Usuń pliki w trybie opisowym, pokazując wiadomość o każdym usuniętym pliku:

`rm {{[-v|--verbose]}} {{ścieżka/do/folderu/*}}`

- Rekursywnie usuń folder oraz wszystkie jego podfoldery:

`rm {{[-r|--recursive]}} {{ścieżka/do/folderu}}`
