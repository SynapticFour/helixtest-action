# For evaluators

What a run of this action is evidence of. Not GA4GH certification. Not a statement that a server was started here.

## What a green run means

The composite action downloads the HelixTest release archive named by `version` (default `v0.1.7`), checks the `.sha256` line for that archive, and, when `run` is not `false`, runs `helixtest --all`. The shell uses `set -euo pipefail`. A green step means that command exited 0.

Exit 0 means no case failed and the overall level is at least `--fail-level` (default `2`). A failed case exits 1 even when the level would otherwise pass. That is HelixTest's own exit rule. The step summary and `helixtest-report.json` list the cases.

## What a green run does not mean

- It does not mean official GA4GH certification.
- It does not mean this action started Ferrum, ga4gh-infra, or any other server. The URLs in the environment have to be a stack the job already started, or a public URL you already trust.
- It does not mean HelixTest's default branch was tested. The default `version` is the release tag `v0.1.7`.
- It does not mean authentication was on, unless the stack you started has authentication on. The GHCR auth-on job is in HelixTest, not in this action.
- It does not issue Passports and it does not write HELIOS evidence.
- `run: false` only installs the binary. A green install-only step does not mean a suite ran.

The claims registry has no stage for this action. This file's pin is `v0.1.7`, which is the default in `action.yml`.

## Contact

[contact@synapticfour.com](mailto:contact@synapticfour.com)
