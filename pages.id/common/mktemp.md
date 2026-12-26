# mktemp

> Buat berkas atau direktori sementara.
> Informasi lebih lanjut: <https://man.openbsd.org/mktemp.1>.

- Buat berkas sementara yang kosong dan cetak jalur absolutnya:

`mktemp`

- Gunakan direktori kustom jika `$TMPDIR` tidak disetel (bawaan: bergantung pada platform, tetapi biasanya `/tmp`):

`mktemp -p /{{jalan/menuju/direktori_sementara}}`

- Gunakan templat jalur kustom (setiap `X` diganti dengan karakter alfanumerik acak):

`mktemp {{/tmp/contoh.XXXXXXXX}}`

- Gunakan templat nama berkas kustom:

`mktemp -t {{contoh.XXXXXXXX}}`

- Buat direktori sementara yang kosong dan cetak jalur absolutnya:

`mktemp -d`
