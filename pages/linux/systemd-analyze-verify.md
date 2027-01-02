# systemd-analyze verify

> Check unit files for errors.
> Also loads the units they reference and reports unknown directives, missing dependencies, missing man pages, and commands that are not executable.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/systemd-analyze.html#systemd-analyze%20verify%20FILE...>.

- Check a unit file for errors:

`systemd-analyze verify {{path/to/file.service}}`

- Check several unit files:

`systemd-analyze verify {{path/to/file1.service path/to/file2.socket ...}}`

- Check a unit file without checking that the man pages listed in `Documentation=` exist:

`systemd-analyze verify --man=no {{path/to/file.service}}`

- Also fail on warnings in the unit and all of its dependencies:

`systemd-analyze verify --recursive-errors yes {{path/to/file.service}}`

- Check a file whose name has no unit type suffix by giving it a unit name:

`systemd-analyze verify {{path/to/file}}:{{name.service}}`

- Check a unit located under an alternate root directory:

`systemd-analyze verify --root {{path/to/root}} {{unit}}`
