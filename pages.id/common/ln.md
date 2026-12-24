# ln

> Buat tautan ke berkas dan direktori.
> Informasi lebih lanjut: <https://www.gnu.org/software/coreutils/manual/html_node/ln-invocation.html>.

- Buat tautan simbolik (symlink) ke suatu berkas atau direktori:

`ln {{[-s|--symbolic]}} /{{jalan/menuju/berkas_atau_direktori}} {{jalan/menuju/symlink}}`

- Buat tautan simbolik yang relatif terhadap lokasi tautan tersebut:

`ln {{[-s|--symbolic]}} {{jalan/menuju/berkas_atau_direktori}} {{jalan/menuju/symlink}}`

- Timpa tautan simbolik yang sudah ada agar menunjuk ke berkas lain:

`ln {{[-sf|--symbolic --force]}} /{{jalan/menuju/berkas_baru}} {{jalan/menuju/symlink}}`

- Buat tautan keras (hard link) ke suatu berkas:

`ln /{{jalan/menuju/berkas}} {{jalan/menuju/hardlink}}`
