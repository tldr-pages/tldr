# docker buildx policy

> Evaluate and test build policies that control which sources a build can use.
> Policies are written in Rego and read from `Dockerfile.rego` in the current directory by default.
> Note: Build policies are currently experimental and require BuildKit 0.27.0 or later.
> More information: <https://docs.docker.com/reference/cli/docker/buildx/policy/>.

- Check whether the policy allows the local build context (no output means it is allowed):

`docker buildx policy eval .`

- Check whether the policy allows an image:

`docker buildx policy eval docker-image://{{image:tag}}`

- Check whether the policy allows a remote source, such as a Git repository or an HTTP URL:

`docker buildx policy eval {{https://github.com/user/repo.git}}`

- Check a source against the policy for another Dockerfile, read from the Dockerfile path with `.rego` appended:

`docker buildx policy eval {{[-f|--file]}} {{path/to/Dockerfile}} {{source}}`

- Print the input a policy receives for an image, fetching extra fields from the registry:

`docker buildx policy eval --print --fields {{image.labels,image.hasProvenance}} docker-image://{{image:tag}}`

- Run all policy tests (`*_test.rego` files) in the current directory:

`docker buildx policy test .`

- Run only the tests whose name contains a specific string:

`docker buildx policy test --run {{string}} .`

- Run tests against the policy for another Dockerfile, read from the Dockerfile path with `.rego` appended:

`docker buildx policy test --filename {{path/to/Dockerfile}} .`
