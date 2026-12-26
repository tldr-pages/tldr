# Set-Volume

> Stel het bestandssysteemlabel van een bestaand volume in of wijzig het.
> Opmerking: dit commando kan alleen gebruikt worden via PowerShell.
> Meer informatie: <https://learn.microsoft.com/powershell/module/storage/set-volume>.

- Wijzig het bestandssysteemlabel van een volume dat is geïdentificeerd met een stationsletter:

`Set-Volume -DriveLetter "D" -NewFileSystemLabel "DataVolume"`

- Wijzig het bestandssysteemlabel van een volume dat is geïdentificeerd met het systeemlabel:

`Set-Volume -FileSystemLabel "OldLabel" -NewFileSystemLabel "NewLabel"`

- Wijzig de eigenschappen van een volume met behulp van een volume-object:

`Set-Volume -InputObject $(Get-Volume -DriveLetter "E") -NewFileSystemLabel "Backup"`

- Geef de modus voor gegevensontdubbeling (Data Deduplication) voor het volume op:

`Set-Volume -DriveLetter "D" -DedupMode Backup`
