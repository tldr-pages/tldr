# cargo bench

> Compileer en voer benchmarks uit.
> Meer informatie: <https://doc.rust-lang.org/cargo/commands/cargo-bench.html>.

- Voer alle benchmarks van een pakket uit:

`cargo bench`

- Stop niet wanneer een benchmark mislukt:

`cargo bench --no-fail-fast`

- Compileer, maar voer de benchmarks niet uit:

`cargo bench --no-run`

- Voer de opgegeven benchmark uit:

`cargo bench --bench {{benchmark}}`

- Benchmark met het opgegeven profiel (standaard: `bench`):

`cargo bench --profile {{profiel}}`

- Benchmark alle voorbeelddoelen:

`cargo bench --examples`

- Benchmark alle binaire doelen:

`cargo bench --bins`

- Benchmark de bibliotheek van het pakket:

`cargo bench --lib`
