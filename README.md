# atlantis-custom

A custom image for running [Atlantis](https://runatlantis.io). It includes tools (besides Terraform) that some provisioning repos need.

## Additional tools
* [Sentry CLI](https://docs.sentry.io/cli/)

## Dependency updates

[Renovate](https://docs.renovatebot.com/) opens pull requests when Atlantis, a tool in the image, or a repo management dependency has a new version.
Every tool in the `Dockerfile` must be copied from the tool's upstream image in a named build stage, so that its version is a tag on a `FROM` line that Renovate can track.
`make update` also updates those `FROM` tags directly, using `scripts/update-dockerfile.py`.

Every action the workflows use is pinned in `.github/workflows/actions.lock`.
Run `gh-actions-lock` (installed by mise) after adding a workflow or changing a `uses:` line; Renovate regenerates the lockfile itself when it bumps an action.
