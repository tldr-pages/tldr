# systemctl isolate

> Start de opgegeven eenheid met zijn afhankelijkheden en stop alle andere.
> Negeert de eenheden met `IgnoreOnIsolate=yes`.
> Meer informatie: <https://www.freedesktop.org/software/systemd/man/latest/systemctl.html#isolate%20UNIT>.

- Schakel naar een target (`.target` wordt aangenomen als er geen extensie is opgegeven):

`systemctl isolate {{doel}}`

- Schakel expliciet naar het grafische target:

`systemctl isolate graphical.target`

- Schakel naar de herstelmodus (enkele gebruiker):

`systemctl isolate rescue.target`

- Schakel naar de noodmodus:

`systemctl isolate emergency.target`
