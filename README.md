# Chainguard Checks demo

A small Python function that returns a shipping quote: $5.00, or free for orders of $50 or more.
It shows how [Chainguard Checks](https://www.chainguard.dev/) can limit what code running in CI is
able to do.

## What the check does

Each pull request runs one check, defined in [`.chainguard/ci.yaml`](.chainguard/ci.yaml). It
installs exact versions of Babel and pytest from Chainguard's private Python library index, using a
download-only identity, and runs the tests.

The check may only connect to the hosts listed under `egress`. With `policy: destroy`, an attempt to
reach any other host stops the run.

You can't read every line of code your CI runs, but you can limit what that code is able to do.

## Limits

- Checks does not detect malicious code. It blocks connections to hosts that aren't listed.
- Code running in the check can still use the download-only access while the check runs.
- Checks is in beta.

## Simulated package

The demo pull request adds a package under `vendor/` that tries to connect to `example.com`. It is a
harmless simulation written for this demo, and it sends only a fixed fake string. A real malicious
package would usually arrive as an installed dependency, where its code would not appear in the diff.
