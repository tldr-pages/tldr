# rm

> Hapus berkas atau direktori.
> Lihat juga: `rmdir`, `trash`.
> Informasi lebih lanjut: <https://www.gnu.org/software/coreutils/manual/html_node/rm-invocation.html>.

- Hapus berkas dari lokasi manapun:

`rm {{jalan/menuju/berkas1 jalan/menuju/berkas2 ...}}`

- Hapus berkas dari lokasi manapun dengan mengabaikan nama-nama file yang tidak ditemukan:

`rm {{[-f|--force]}} {{jalan/menuju/berkas1 jalan/menuju/berkas2 ...}}`

- Hapus banyak berkas secara [i]nteraktif, dengan meminta konfirmasi sebelum setiap penghapusan:

`rm {{[-i|--interactive]}} {{jalan/menuju/berkas1 jalan/menuju/berkas2 ...}}`

- Hapus berkas dengan mode [v]erbose, mencetak pesan untuk setiap file yang terhapus:

`rm {{[-v|--verbose]}} {{jalan/menuju/berkas1 jalan/menuju/berkas2 ...}}`

- Hapus direktori dan semua subdirektorinya secara [r]ekursif:

`rm {{[-r|--recursive]}} {{jalan/menuju/berkas_atau_direktori1 jalan/menuju/berkas_atau_direktori2 ...}}`
