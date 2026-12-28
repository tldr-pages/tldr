# tlmgr postaction

> Carry out post actions (`shortcut`, `fileassoc`, or `script`) for TeX Live packages.
> More information: <https://www.tug.org/texlive/doc/tlmgr.html#postaction>.

- Run the `shortcut` post action for a package when installing:

`tlmgr postaction install shortcut {{package}}`

- Run the `fileassoc` post action for a package when installing:

`tlmgr postaction install fileassoc {{package}}`

- Run the `script` post action for a package when installing:

`tlmgr postaction install script {{package}}`

- Remove the `shortcut` post action for a package when uninstalling:

`tlmgr postaction remove shortcut {{package}}`

- Run a post action for all packages:

`tlmgr postaction --all install fileassoc`

- Run a post action only in user-accessible locations:

`tlmgr postaction --windowsmode user install shortcut {{package}}`

- Overwrite all file associations with TeX Live programs:

`tlmgr postaction --fileassocmode 2 install fileassoc {{package}}`
