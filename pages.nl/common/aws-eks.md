# aws eks

> Beheer addons, clusters en nodegroups van Amazon Elastic Kubernetes Service (EKS).
> Amazon EKS is een service om Kubernetes eenvoudig op AWS te draaien.
> Meer informatie: <https://docs.aws.amazon.com/cli/latest/reference/eks/>.

- Maak een EKS-cluster aan:

`aws eks create-cluster --name {{cluster_naam}} --role-arn {{eks_service_rol_arn}} --resources-vpc-config subnetIds={{subnet_ids}},securityGroupIds={{beveiligingsgroep_ids}}`

- Werk kubeconfig bij om verbinding te maken met het EKS-cluster:

`aws eks update-kubeconfig --name {{cluster_naam}}`

- Toon beschikbare EKS-clusters:

`aws eks list-clusters`

- Beschrijf de details van een EKS-cluster:

`aws eks describe-cluster --name {{cluster_naam}}`

- Verwijder een EKS-cluster:

`aws eks delete-cluster --name {{cluster_naam}}`

- Toon nodegroups in een EKS-cluster:

`aws eks list-nodegroups --cluster-name {{cluster_naam}}`

- Beschrijf de details van een nodegroup:

`aws eks describe-nodegroup --cluster-name {{cluster_naam}} --nodegroup-name {{nodegroup_naam}}`
