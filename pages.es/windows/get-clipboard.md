# Get-Clipboard

> Un comando de PowerShell para obtener el contenido del portapapeles.
> Nota: `gcb` puede utilizarse como alias de `Get-Clipboard`.
> Más información: <https://learn.microsoft.com/powershell/module/microsoft.powershell.management/get-clipboard>.

- Obtiene el texto del portapapeles:

`Get-Clipboard`

- Obtiene el contenido del portapapeles en un formato de texto específico:

`Get-Clipboard -TextFormatType {{Text|Html|Rtf}}`

- Obtiene el contenido sin procesar del portapapeles:

`Get-Clipboard -Raw`

- Recupera una imagen:

`Get-Clipboard -Format Image`

- Obtiene las rutas de los archivos copiadas en el Explorador:

`Get-Clipboard -Format FileDropList`
