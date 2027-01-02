# rm

> Ta bort filer eller mappar.
> Se även: `rmdir`, `trash`.
> Mer information: <https://www.gnu.org/software/coreutils/manual/html_node/rm-invocation.html>.

- Ta bort filer från godtyckliga ställen:

`rm {{sökväg/till/fil1 sökväg/till/en/annan/fil2 ...}}`

- Interaktivt ta bort flera filer, genom att fråga om borttagning för varje fil:

`rm {{[-i|--interactive]}} {{fil(er)}}`

- Ta bort filer och visa ett meddelande för varje borttagning:

`rm {{[-v|--verbose]}} {{sökväg/till/mapp/*}}`

- Rekursivt ta bort en mapp och dess undermappar:

`rm {{[-r|--recursive]}} {{sökväg/till/mapp}}`
