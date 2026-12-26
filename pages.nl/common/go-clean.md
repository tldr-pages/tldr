# go clean

> Verwijder objectbestanden en gecachete bestanden.
> Meer informatie: <https://pkg.go.dev/cmd/go#hdr-Remove_object_files_and_cached_files>.

- Toon de verwijdercommando's in plaats van daadwerkelijk iets te verwijderen:

`go clean -n`

- Verwijder de buildcache:

`go clean -cache`

- Verwijder alle gecachete testresultaten:

`go clean -testcache`

- Verwijder de modulecache:

`go clean -modcache`
