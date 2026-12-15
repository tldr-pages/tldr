# ugrep

> Herramienta de búsqueda ultrarrápida con interfaz de usuario de consulta (TUI).
> Más información: <https://github.com/Genivia/ugrep#man-page>.

- Inicia una interfaz de usuario de consulta (TUI) para buscar archivos en el directorio actual de forma recursiva (`<Ctrl z>` para obtener ayuda):

`ugrep {{[-Q|--query]}}`

- Busca de forma recursiva en el directorio actual los archivos que contengan un patrón de búsqueda `regex`:

`ugrep "{{patrón_de_búsqueda}}"`

- Busca en un archivo específico o en todos los archivos de un directorio concreto, mostrando los números de línea de las coincidencias:

`ugrep {{[-n|--line-number]}} "{{patrón_de_búsqueda}}" {{ruta/al/archivo_o_directorio}}`

- Busca de forma recursiva en todos los archivos del directorio actual e imprime el nombre de cada archivo que coincida:

`ugrep {{[-l|--files-with-matches]}} "{{patrón_de_búsqueda}}"`

- Realiza una búsqueda aproximada en archivos con hasta 3 caracteres adicionales, faltantes o que no coincidan en el patrón:

`ugrep {{[-Z|--fuzzy=]}}3 "{{patrón_de_búsqueda}}"`

- Busca también de forma recursiva en archivos comprimidos, Zip y archivos `.tar`:

`ugrep {{[-z|--decompress]}} "{{patrón_de_búsqueda}}"`

- Busca solo archivos cuyos nombres coincidan con un patrón `glob` específico:

`ugrep {{[-g | --glob=]}}"{{patrón_glob}}" "{{patrón_de_búsqueda}}"`

- Busca solo archivos fuente de C++ (utiliza `--file-type=list` para mostrar todos los tipos de archivo):

`ugrep {{[-t |--file-type=]}}cpp "{{patrón_de_búsqueda}}"`
