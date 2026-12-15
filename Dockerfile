# Every version in this file must be a tag on a FROM line, so that Renovate
# and scripts/update-dockerfile.py can update it: copy each tool from its
# upstream image in a named stage.
FROM getsentry/sentry-cli:4.8.0 AS sentry-cli

# The Debian variant of the Atlantis image, because Sentry CLI needs glibc.
FROM ghcr.io/runatlantis/atlantis:v0.50.0-debian

COPY --from=sentry-cli /usr/local/bin/sentry /usr/local/bin/sentry

# Fail the build if the binary can't run on this base image.
RUN SENTRY_CLI_NO_UPDATE_CHECK=1 sentry --version
