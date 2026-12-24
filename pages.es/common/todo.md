# todo

> Un gestor de tareas para la línea de comandos sencillo y basado en estándares.
> Más información: <https://todoman.readthedocs.io/en/stable/man.html>.

- Muestra tareas que se pueden iniciar:

`todo list --startable`

- Añade una nueva tarea a la lista de trabajo:

`todo new {{cosa_que_hacer}} {{[-l|--list]}} {{trabajo}}`

- Añade una ubicación a una tarea con un ID determinado:

`todo edit --location {{nombre_ubicación}} {{id_tarea}}`

- Muestra detalles sobre una tarea:

`todo show {{tarea_id}}`

- Marca como completadas las tareas con los ID especificados:

`todo done {{tarea_id1 tarea_id2 ...}}`

- Elimina una tarea:

`todo delete {{tarea_id}}`

- Elimina las tareas completadas y restablece los IDs de las tareas restantes:

`todo flush`
