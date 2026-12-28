# hyperfine

> Ein Werkzeug zum Durchführen von Benchmarks.
> Weitere Informationen: <https://manned.org/hyperfine>.

- Führe einen einfachen Benchmark mit mindestens 10 Durchläufen aus:

`hyperfine '{{make}}'`

- Führe einen vergleichenden Benchmark aus:

`hyperfine '{{make target1}}' '{{make target2}}'`

- Ändere die Mindestanzahl an Benchmark-Durchläufen:

`hyperfine {{[-m|--min-runs]}} {{7}} '{{make}}'`

- Führe einen Benchmark mit Aufwärmdurchläufen (Warmup) aus:

`hyperfine {{[-w|--warmup]}} {{5}} '{{make}}'`

- Führe vor jedem Benchmark-Durchlauf einen Befehl aus (z. B. zum Leeren von Caches):

`hyperfine {{[-p|--prepare]}} '{{make clean}}' '{{make}}'`

- Führe einen Benchmark aus, bei dem sich ein Parameter pro Durchlauf ändert:

`hyperfine {{[-p|--prepare]}} '{{make clean}}' {{[-P|--parameter-scan]}} {{num_threads}} {{1}} {{10}} '{{make --jobs {num_threads}}}'`
