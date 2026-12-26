# ssh-agent

> Start een SSH-agentproces.
> Opmerking: Een SSH-agent houdt ontsleutelde SSH-sleutels in het geheugen totdat ze worden verwijderd of het proces wordt beëindigd.
> Zie ook: `ssh-add`.
> Meer informatie: <https://man.openbsd.org/ssh-agent>.

- Start een SSH-agent voor de huidige shell:

`eval $(ssh-agent)`

- Beëindig de momenteel draaiende agent:

`ssh-agent -k`
