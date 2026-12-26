# kubectl port-forward

> Перенаправлять один или несколько локальных портов в под.
> Больше информации: <https://kubernetes.io/docs/reference/kubectl/generated/kubectl_port-forward/>.

- Перенаправить локальные порты 5000 и 6000 на порты пода 5000 и 6000:

`kubectl port-forward {{[po|pods]}}/{{имя_пода}} 5000 6000`

- Перенаправить случайный локальный порт на порт пода 5000:

`kubectl port-forward {{[po|pods]}}/{{имя_пода}} :5000`

- Перенаправить локальные порты 5000 и 6000 на порты развёртывания 5000 и 6000:

`kubectl port-forward {{[deploy|deployment]}}/{{имя_развёртывания}} 5000 6000`

- Перенаправить локальный порт 8443 на порт сервиса с именем https:

`kubectl port-forward {{[svc|service]}}/{{имя_сервиса}} 8443:https`

- Перенаправить порт 8888 на всех адресах на порт пода 5000:

`kubectl port-forward {{[po|pods]}}/{{имя_пода}} 8888:5000 --address 0.0.0.0`

- Перенаправить порт 8888 на localhost и выбранном IP на порт пода 5000:

`kubectl port-forward {{[po|pods]}}/{{имя_пода}} 8888:5000 --address localhost,{{10.19.21.23}}`
