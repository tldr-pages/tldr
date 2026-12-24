# which

> Cari lokasi suatu program di dalam `$PATH` milik pengguna.
> Lihat juga: `whereis`, `type`.
> Informasi lebih lanjut: <https://manned.org/which>.

- Cari di dalam variabel lingkungan `$PATH` dan tampilkan lokasi semua berkas executable yang cocok:

`which {{executable}}`

- Jika ada beberapa executable yang cocok, tampilkan semuanya:

`which {{[-a|--all]}} {{executable}}`
