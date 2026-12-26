# tail

> Tampilkan bagian akhir dari berkas.
> Lihat juga: `head`.
> Informasi lebih lanjut: <https://www.gnu.org/software/coreutils/manual/html_node/tail-invocation.html>.

- Tampilkan 10 baris terakhir dari berkas:

`tail {{jalan/menuju/berkas}}`

- Tampilkan 10 baris terakhir dari beberapa berkas:

`tail {{jalan/menuju/berkas1 jalan/menuju/berkas2 ...}}`

- Tampilkan 5 baris terakhir dari berkas:

`tail {{[-5|--lines 5]}} {{jalan/menuju/berkas}}`

- Cetak isi berkas mulai dari nomor baris tertentu:

`tail {{[-n|--lines]}} +{{jumlah}} {{jalan/menuju/berkas}}`

- Cetak sejumlah byte tertentu dari akhir berkas:

`tail {{[-c|--bytes]}} {{jumlah}} {{jalan/menuju/berkas}}`

- Cetak baris-baris terakhir dari berkas dan terus baca berkas tersebut hingga `<Ctrl c>` ditekan:

`tail {{[-f|--follow]}} {{jalan/menuju/berkas}}`

- Terus baca berkas hingga `<Ctrl c>` ditekan, meskipun berkas tidak dapat diakses:

`tail {{[-F|--retry --follow]}} {{jalan/menuju/berkas}}`

- Tampilkan `jumlah` baris terakhir dari berkas dan perbarui setiap `detik` detik:

`tail {{[-n|--lines]}} {{jumlah}} {{[-s|--sleep-interval]}} {{detik}} {{[-f|--follow]}} {{jalan/menuju/berkas}}`
