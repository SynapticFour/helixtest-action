# Reference

Details the README points at. Inputs and the usage example stay in the README. Defaults are the `default:` lines in `action.yml`.

## Pin

| What | Value |
|------|--------|
| This action | Pin a commit SHA. The default branch moves. Do not use `@main` as the primary example. |
| HelixTest archive | GitHub Release `v0.1.7` (`helixtest-*.tar.gz` plus the matching line in `.sha256`). `action.yml` sets `version` default to `v0.1.7`. |
| Schema source of truth | Published GA4GH OpenAPI, vendored in HelixTest. The Ferrum [utoipa dump](https://github.com/SynapticFour/Ferrum/blob/main/docs/openapi/ferrum.openapi.json) is an implementation map only. |
| Default `--mode` | `generic` |

HelixTest's default branch may be later than tag `v0.1.7`. This action downloads the release archive for the `version` input. It does not build the default branch. The archive is required: the binary looks for `profiles/` next to itself, and the bare binary asset does not include that directory.

## Modes

| Mode | What it runs | What it is not |
|------|----------------|----------------|
| `generic` | Public GA4GH HTTP APIs at the URLs you set. This is the default. | Not a Ferrum-specific profile. Not certification. |
| `ferrum` | HelixTest against a running Ferrum, or a compatible HTTP surface. | Not authentication unless your stack turned it on. |
| `ferrum+infra` | The same, plus ga4gh-infra (broker, registry, Passport-on-DRS). The stack must already be up. | Not this action starting Compose. |
| `ferrum-africa` | The Africa profile selected by HelixTest's `--africa-profile`. Pass that flag through `extra-args` if you need one other than `all`. | Not this action starting a stack. |
| GHCR auth-on | HS256 JWT on published `ferrum:edge` | Not this action. That job lives in HelixTest. |

`generic` against a Beacon you already started:

```yaml
- uses: SynapticFour/helixtest-action@SHA
  with:
    version: v0.1.7
    mode: generic
    only: beacon
    beacon-url: http://127.0.0.1:5050/ga4gh/beacon/v2
```

`ferrum+infra` after you started Ferrum `make up-pilot-local`, or the equivalent. Set the service URLs the profile does not already match. HelixTest reads `BEACON_URL`, `WES_URL`, `TES_URL`, `DRS_URL`, `TRS_URL`, `HTSGET_URL`, and `AUTH_URL`. It does not read `GATEWAY_BASE`.

Replace `SHA` with the commit you have read.

## Runners

Release archives exist for linux-gnu x86_64, linux-gnu aarch64, and darwin aarch64. `action.yml` maps `Linux-x86_64`, `Linux-aarch64`, `Linux-arm64`, and `Darwin-arm64` to those archives. Any other runner fails and prints that list. There is no Windows archive.

## What this is not

- Not a Ferrum installer
- Not a combined product
- Not Passport issuance
- Not HELIOS pipeline evidence

CLI install notes: [HelixTest INSTALL](https://github.com/SynapticFour/HelixTest/blob/main/docs/INSTALL.md).
