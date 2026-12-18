# tlmgr postaction

> Manually run post-install and post-remove actions for TeX Live packages.
> More information: <https://www.tug.org/texlive/doc/tlmgr.html#postaction>.

- Run a post-install action for a specific package:

`tlmgr postaction install {{script|shortcut|fileassoc}} {{package}}`

- Run a post-remove action for a specific package:

`tlmgr postaction remove {{script|shortcut|fileassoc}} {{package}}`

- Run post-install scripts for all installed packages:

`tlmgr postaction --all install script`

- Install shortcuts for all packages on Windows in user or admin mode:

`tlmgr postaction --w32mode={{user|admin}} --all install shortcut`

- Configure file associations for all packages on Windows:

`tlmgr postaction --w32mode={{user|admin}} --fileassocmode={{1|2}} --all install fileassoc`
