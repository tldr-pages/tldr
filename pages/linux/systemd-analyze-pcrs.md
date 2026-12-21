# systemd-analyze pcrs

> Show the values of the platform configuration registers (PCRs) of the TPM2..
> See also: `systemd-analyze`.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/systemd-analyze.html>.

- Show all PCR values::

``systemd-analyze pcrs``

- Show only specific PCRs::

``systemd-analyze pcrs {{0}} {{7}}``
