# Each tool is pulled from its upstream image in its own stage so that Renovate
# can track every version in this file. Tools without an upstream image can be
# installed with an ARG annotated with a "# renovate:" comment instead; see
# https://docs.renovatebot.com/presets-customManagers/#custommanagersdockerfileversions
FROM getsentry/sentry-cli:3.8.0 AS sentry-cli

FROM ghcr.io/runatlantis/atlantis:v0.48.1

COPY --from=sentry-cli /bin/sentry-cli /usr/local/bin/sentry-cli
