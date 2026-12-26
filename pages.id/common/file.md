# file

> Tentukan jenis berkas.
> Lihat juga: `stat`.
> Informasi lebih lanjut: <https://manned.org/file>.

- Tampilkan deskripsi jenis berkas tertentu:

`file {{jalan/menuju/berkas}}`

- Jangan cetak jalur berkas:

`file {{[-b|--brief]}} {{jalan/menuju/berkas}}`

- Periksa isi berkas zip dan tentukan jenis berkas di dalamnya:

`file {{[-z|--uncompress]}} {{jalan/menuju/berkas.zip}}`

- Izinkan `file` bekerja dengan berkas khusus atau berkas perangkat:

`file {{[-s|--special-files]}} {{jalan/menuju/berkas}}`

- Jangan berhenti pada kecocokan jenis berkas pertama; lanjutkan hingga akhir berkas:

`file {{[-k|--keep-going]}} {{jalan/menuju/berkas}}`

- Tentukan jenis enkoding MIME berkas:

`file {{[-i|--mime]}} {{jalan/menuju/berkas}}`
