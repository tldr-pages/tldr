# kubectl exec

> Выполнять команду в контейнере.
> Больше информации: <https://kubernetes.io/docs/reference/kubectl/generated/kubectl_exec/>.

- Открыть Bash в поде, используя первый контейнер по умолчанию:

`kubectl exec {{имя_пода}} {{[-it|--stdin --tty]}} -- bash`
