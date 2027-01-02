# pw

> Manage system users and groups.
> More information: <https://man.freebsd.org/cgi/man.cgi?pw(8)>.

- Add a user, create ther make home directory, set shell for user and set supplementary groups:

`pw useradd {{username}} -m -d {{home_directory}} -s {{shell}} -G {{group1,group2}}`
