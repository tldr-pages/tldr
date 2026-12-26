# jj simplify-parents

> Vereenvoudig de bovenliggende verbindingen voor de opgegeven revisie(s).
> Bijvoorbeeld: "A -> B -> C | A -> C" wordt vereenvoudigd tot "A -> B -> C".
> Meer informatie: <https://docs.jj-vcs.dev/latest/cli-reference/#jj-simplify-parents>.

- Vereenvoudig de bovenliggende verbindingen van opgegeven revisies:

`jj simplify-parents {{[-r|--revisions]}} {{revsets}}`

- Vereenvoudig de bovenliggende verbindingen van opgegeven revisies en de bomen van hun nakomelingen:

`jj simplify-parents {{[-s|--source]}} {{revsets}}`
