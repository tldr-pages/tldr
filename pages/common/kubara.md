# kubara

> Opinionated CLI for building, distributing, and bootstrapping multi-cluster Kubernetes platforms via pure GitOps.
> More information: <https://docs.kubara.io/>.

- Initialize kubara configuration for a GitOps repository, or for a local evaluation setup:

`kubara init {{[--local]}}`

- Generate Helm and Terraform artifacts from catalog templates:

`kubara generate`

- Bootstrap prerequisite CRDs and Argo CD onto a cluster, or a local evaluation cluster:

`kubara bootstrap {{[--local]}} {{cluster_name}}`

- Add a spoke cluster to the configuration:

`kubara cluster add {{cluster_name}}`

- Check if the Kubernetes cluster can be reached:

`kubara --test-connection`
