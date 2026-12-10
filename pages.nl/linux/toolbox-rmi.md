# toolbox rmi

> Verwijder Toolbx-images.
> Zie ook: `toolbox rm`.
> Meer informatie: <https://manned.org/toolbox-rmi>.

- Verwijder een of meer Toolbx-images:

`toolbox rmi {{imagenaam1 imagenaam2 ...}}`

- Verwijder alle Toolbx-images:

`toolbox rmi {{[-a|--all]}}`

- Forceer het verwijderen van een Toolbx-image die momenteel door een container wordt gebruikt (de container wordt dan ook verwijderd):

`toolbox rmi {{[-f|--force]}} {{imagenaam}}`
