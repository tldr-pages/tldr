# kubectl set

> Werk velden van bestaande applicatieresources bij.
> Meer informatie: <https://kubernetes.io/docs/reference/kubectl/generated/kubectl_set/>.

- Werk de image van een container in een deployment bij:

`kubectl set image {{[deploy|deployment]}}/{{deploymentnaam}} {{containernaam}}={{image}}`

- Werk de image van alle containers in een deployment bij:

`kubectl set image {{[deploy|deployment]}}/{{deploymentnaam}} *={{image}}`

- Stel resourcelimieten (CPU en geheugen) in op een deployment:

`kubectl set resources {{[deploy|deployment]}}/{{deploymentnaam}} --limits cpu={{cpu_limiet}},memory={{geheugenlimiet}}`

- Stel een omgevingsvariabele in op een deployment:

`kubectl set env {{[deploy|deployment]}}/{{deploymentnaam}} {{variabelenaam}}={{waarde}}`

- Verwijder een omgevingsvariabele van een deployment:

`kubectl set env {{[deploy|deployment]}}/{{deploymentnaam}} {{variabelenaam}}-`

- Importeer omgevingsvariabelen uit een secret of ConfigMap:

`kubectl set env --from {{secret|configmap}}/{{resourcenaam}} {{[deploy|deployment]}}/{{deploymentnaam}}`

- Werk het serviceaccount van een deployment bij:

`kubectl set {{[sa|serviceaccount]}} {{[deploy|deployment]}}/{{deploymentnaam}} {{serviceaccountnaam}}`
