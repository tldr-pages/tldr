# kaggle kernels

> Beheer Kaggle-kernels.
> Meer informatie: <https://github.com/Kaggle/kaggle-api/blob/main/docs/README.md#kernels>.

- Toon alle kernels:

`kaggle {{[k|kernels]}} list`

- Toon de uitvoerbestanden van een kernel:

`kaggle {{[k|kernels]}} files {{kernel_naam}}`

- Initialiseer het metadatabestand voor een kernel (standaard in de huidige map):

`kaggle {{[k|kernels]}} init {{[-p|--path]}} {{pad/naar/map}}`

- Push nieuwe code naar een kernel en voer de kernel uit:

`kaggle {{[k|kernels]}} push {{[-p|--path]}} {{pad/naar/map}}`

- Haal een kernel op:

`kaggle {{[k|kernels]}} pull {{kernel_naam}} {{[-p|--path]}} {{pad/naar/map}}`

- Haal de uitvoerdata van de laatste kernelrun op:

`kaggle {{[k|kernels]}} output {{kernel_naam}}`

- Toon de status van de laatste kernelrun:

`kaggle {{[k|kernels]}} status {{kernel_naam}}`
