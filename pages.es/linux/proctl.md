# proctl

> Gestiona licencias de proyectos e idiomas, cambiar entre licencias de plantillas.
> Más información: <https://github.com/CreativeCodeCat/proctl>.

- Lista licencias disponibles:

`proctl {{[-ll|-list-licenses]}}`

- Lista de idiomas disponibles:

`proctl {{[-lL|-list-languages]}}`

- Selecciona una licencia en un menú FZF:

`proctl {{[-pl|-pick-license]}}`

- Selecciona un idioma en un menú FZF:

`proctl {{[-pL|-pick-language]}}`

- Elimina todas las licencias del proyecto actual:

`proctl {{[-r|-remove-license]}}`

- Crea una nueva plantilla de licencia:

`proctl {{[-t|-new-template]}}`

- Elimina una licencia de las plantillas:

`proctl {{[-R|-delete-license]}} {{@nombre_licencia1 @nombre_licencia2 ...}}`

- Muestra esta lista de comandos:

`proctl {{[-h|-help]}}`
