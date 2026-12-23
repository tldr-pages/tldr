# virsh pool-list

> Toon informatie over opslagpools voor virtuele machines.
> Zie ook: `virsh pool-autostart`, `virsh pool-define-as`.
> Meer informatie: <https://manned.org/virsh>.

- Toon de naam, de status en of autostart is in- of uitgeschakeld voor actieve opslagpools:

`virsh pool-list`

- Toon informatie over actieve en inactieve of alleen inactieve opslagpools:

`virsh pool-list --{{all|inactive}}`

- Toon uitgebreide informatie over persistentie, capaciteit, toewijzing en beschikbare ruimte voor actieve opslagpools:

`virsh pool-list --details`

- Toon informatie over actieve opslagpools waarvoor autostart is in- of uitgeschakeld:

`virsh pool-list --{{autostart|no-autostart}}`

- Toon informatie over actieve opslagpools die persistent of tijdelijk zijn:

`virsh pool-list --{{persistent|transient}}`

- Toon de naam en UUID van actieve opslagpools:

`virsh pool-list --name --uuid`
