# atlantis-custom

A custom image for running [Atlantis](https://runatlantis.io). It includes tools (besides Terraform) that some provisioning repos need.

## Additional tools
* [Sentry CLI](https://docs.sentry.io/cli/)

## Dependency updates

[Renovate](https://docs.renovatebot.com/) opens pull requests when Atlantis, a tool in the image, or a repo management dependency has a new version.
Every tool in the `Dockerfile` must have a version that Renovate can track: either copy it from the tool's upstream image in a named build stage, or install it with an `ARG` annotated with a [`# renovate:` comment](https://docs.renovatebot.com/presets-customManagers/#custommanagersdockerfileversions).
`make update` also updates the image versions in the `Dockerfile` directly, using `scripts/update-dockerfile.py`. That only covers `FROM` lines, so tools installed through an annotated `ARG` are left to Renovate.
