# ansible-pull

> Haal Ansible-playbooks op uit een VCS-repository en voer ze uit voor de lokale host.
> Meer informatie: <https://docs.ansible.com/projects/ansible/latest/cli/ansible-pull.html>.

- Haal een playbook op uit een VCS en voer het standaard `local.yml`-playbook uit:

`ansible-pull {{[-U|--url]}} {{repository_url}}`

- Haal een playbook op uit een VCS en voer een specifiek playbook uit:

`ansible-pull {{[-U|--url]}} {{repository_url}} {{playbook}}`

- Haal een playbook op uit een VCS op een specifieke branch en voer een specifiek playbook uit:

`ansible-pull {{[-U|--url]}} {{repository_url}} {{[-C|--checkout]}} {{branch}} {{playbook}}`

- Haal een playbook op uit een VCS, geef een hostbestand op en voer een specifiek playbook uit:

`ansible-pull {{[-U|--url]}} {{repository_url}} {{[-i|--inventory]}} {{hosts_bestand}} {{playbook}}`
