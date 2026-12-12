# ufw logging

> Configureer het loggen van firewallgebeurtenissen.
> Opmerking: de logniveaus `high` en `full` kunnen snel schijfruimte vullen.
> Meer informatie: <https://manned.org/ufw>.

- Schakel logging in met het standaardniveau (low):

`sudo ufw logging on`

- Schakel logging uit:

`sudo ufw logging off`

- Stel het logniveau in:

`sudo ufw logging {{low|medium|high|full}}`

- Log nieuwe verbindingen (`log`) of alle pakketten (`log-all`) die met een regel overeenkomen:

`sudo ufw {{allow|deny|reject|limit}} {{log|log-all}} {{22/tcp}}`
