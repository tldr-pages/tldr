# terraform destroy

> Уничтожать все объекты, управляемые конфигурацией Terraform.
> Больше информации: <https://developer.hashicorp.com/terraform/cli/commands/destroy>.

- Уничтожить всю инфраструктуру в текущем каталоге:

`terraform destroy`

- Уничтожить инфраструктуру, пропустив интерактивное одобрение:

`terraform destroy -auto-approve`

- Уничтожить определённый ресурс:

`terraform destroy -target {{тип_ресурса.имя_ресурса[индекс_экземпляра]}}`

- Указать значения для входных переменных:

`terraform destroy -var '{{имя1}}={{значение1}}' -var '{{имя2}}={{значение2}}'`

- Указать значения для входных переменных из файла:

`terraform destroy -var-file {{путь/к/файлу.tfvars}}`

- Уничтожить инфраструктуру с компактными предупреждениями:

`terraform destroy -compact-warnings`
