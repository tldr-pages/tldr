# zathura

> Un visualizzatore di documenti modale in stile Vim, con una riga di comando integrata.
> Assicurati che sia installato un backend (poppler, PostScript o DjVu).
> Maggiori informazioni: <https://pwmt.org/projects/zathura/>.

- Apri un file:

`zathura {{percorso/del/file}}`

- Spostati a sinistra/in basso/in alto/a destra:

`{{<h>|<j>|<k>|<l>|<ArrowKeys>}}`

- Ruota:

`<r>`

- Inverti i colori:

`<Ctrl r>`

- Cerca nel testo una data stringa:

`</>{{stringa}}`

- Crea/elimina segnalibri:

`<:>{{bmark|bdelete}} {{nome_segnalibro}}<Enter>`

- Elenca i segnalibri:

`<:>blist<Enter>`

- Segui i link:

`<f>{{numero_link}}<Enter>`
