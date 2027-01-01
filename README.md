# helixtest-action

helixtest-action downloads a published HelixTest program and runs it against an HTTP service the job already started.

For someone who wants that check in GitHub Actions without building HelixTest in the job.

**Status: No public status is recorded.** The claims registry has no stage for this action.

The program is the HelixTest release `v0.2.4`, taken from that release's archive so the binary sits next to its profiles. Results are not GA4GH certification. The action does not start Ferrum, ga4gh-infra, or any other server. Signed evidence stays in [HELIOS](https://github.com/SynapticFour/HELIOS).

## What it does

- It downloads the release archive for the runner (`helixtest` plus `profiles/`) and checks the `.sha256` line for that archive. The checksum file also names the bare binary. Checking the whole file would fail, because the action does not keep that second file.
- It runs `helixtest --all --mode` with `--report json` and `--fail-level`. `only` adds `--only`. `--only` without `--all` exits 0 and runs nothing, so this action always passes `--all`.
- The default mode is `generic`. That talks to public GA4GH HTTP APIs. `ferrum`, `ferrum-africa`, and `ferrum+infra` are opt-in, and the stack has to be up already.
- It writes the JSON report and a short step summary: how many cases passed, failed, and were skipped, and the names of the failed cases.

## Limits

- A green run means `helixtest` exited 0. Any failed case exits 1, and a level below `fail-level` exits 1. It does not mean GA4GH certification, and it does not mean a server was started by this action. See [docs/FOR-EVALUATORS.md](docs/FOR-EVALUATORS.md).
- The default pin is HelixTest `v0.2.4`, the default of `version` in `action.yml`. That tag is not HelixTest's default branch. This action does not build that branch.
- Release archives exist for linux-gnu x86_64, linux-gnu aarch64, and darwin aarch64. Other runners fail with that list. There is no Windows archive.
- URL inputs set `BEACON_URL`, `WES_URL`, `TES_URL`, `DRS_URL`, `TRS_URL`, `HTSGET_URL`, and `AUTH_URL`. For htsget, HelixTest can also read `GATEWAY_BASE`; this action does not set it.
- This action does not turn authentication on, does not issue Passports, and is not HELIOS.

## Quick start

Point the inputs at a service you already started.

```yaml
- uses: SynapticFour/helixtest-action@SHA
  with:
    version: v0.2.4
    mode: generic
    only: beacon
    fail-level: "2"
    beacon-url: http://127.0.0.1:5050/ga4gh/beacon/v2
```

Replace `SHA` with the 40-character commit you have read. Do not use `@main` as the pin. Empty `only` runs the whole suite. `run: "false"` only installs the archive.

You should see the step summary list passed, failed, and skipped cases, and the JSON report at `helixtest-report.json`. A missing archive for the runner prints the published list and exits 1. A closed port exits 1 and the report names the failed cases.

## Inputs

| Input | Required | Default | What it does |
|-------|----------|---------|--------------|
| `version` | no | `v0.2.4` | HelixTest GitHub Release tag. The action downloads the archive. |
| `mode` | no | `generic` | `helixtest --mode`. `generic`, `ferrum`, `ferrum-africa`, or `ferrum+infra`. Does not start servers. |
| `profile` | no | empty | Optional `--profile`, for example `ferrum-infra-pilot`. Profiles are in the release archive. |
| `only` | no | empty | Comma-separated `--only` services. Empty runs the whole suite. The action always passes `--all`. |
| `fail-level` | no | `2` | Minimum level 0–5. A failed case also exits 1. |
| `beacon-url`, `wes-url`, `tes-url`, `drs-url`, `trs-url`, `htsget-url`, `auth-url` | no | empty | Set the matching `*_URL` variable when not empty. |
| `report-path` | no | `helixtest-report.json` | JSON report. The output `report-path` is the absolute path. |
| `verbose` | no | `false` | Pass `--verbose`. |
| `extra-args` | no | empty | Extra arguments, split on spaces. Do not put secrets here. |
| `run` | no | `true` | `false` only installs the archive. |
| `github-token` | no | `${{ github.token }}` | Token for the public release download. |

Modes, the `ferrum+infra` example, and runners: [docs/REFERENCE.md](docs/REFERENCE.md).

## Documentation

Every file under `docs/` is listed in [docs/README.md](docs/README.md).

### Tutorial

The usage example above is the tutorial. There is no separate getting-started page.

### How-to guides

- [Modes and runners](docs/REFERENCE.md)

### Reference

- [For evaluators](docs/FOR-EVALUATORS.md)
- [Who it is for](docs/IDENTITY.md)
- [Changelog](CHANGELOG.md)
- [Security](SECURITY.md)

### Explanation

The checks live in [HelixTest](https://github.com/SynapticFour/HelixTest). This repository only downloads a published binary and runs it.

## Licence

Apache License 2.0. The file is [LICENSE](LICENSE). GitHub reports this repository's licence as Other. The licence file in the tree is Apache-2.0. There is no separate licence claim in the registry.

## Cite

Use [CITATION.cff](CITATION.cff). Prefer that file over a hand-copied line.

## Website

- Open tools: [https://synapticfour.com/en/offene-werkzeuge/](https://synapticfour.com/en/offene-werkzeuge/)
- Technical profile: [https://synapticfour.com/en/technical/code/](https://synapticfour.com/en/technical/code/)

The same pages exist in German (`/de/offene-werkzeuge/`, `/de/technik/code/`) and in French (`/fr/offene-werkzeuge/`, `/fr/technique/code/`).

The map of repositories: [profile/README.md](https://github.com/SynapticFour/.github/blob/main/profile/README.md).

Contact: [contact@synapticfour.com](mailto:contact@synapticfour.com)
