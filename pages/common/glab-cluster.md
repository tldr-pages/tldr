# glab cluster

> Manage GitLab Agents for Kubernetes and their clusters.
> More information: <https://gitlab.com/gitlab-org/cli/-/blob/main/docs/source/cluster/_index.md>.

- List the agents of the current project:

`glab cluster agent list`

- Get a token for a specific agent:

`glab cluster agent get-token --agent {{123}}`

- Update the kubeconfig file for a specific agent:

`glab cluster agent update-kubeconfig --agent {{123}}`

- Update the kubeconfig file and use the agent as the default context:

`glab cluster agent update-kubeconfig --agent {{123}} --use-context`

- Check a group for agents using deprecated GitOps manifest settings:

`glab cluster agent check-manifest-usage --group {{group_id}}`

- List the agents of a different repository:

`glab cluster agent list --repo {{owner}}/{{repository}}`
