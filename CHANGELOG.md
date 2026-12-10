# Changelog

## [Unreleased]

### Changed

- Default HelixTest pin is release **v0.1.7**. The action installs the release archive, so `profiles/` sits next to the binary. The bare binary cannot see profiles.
- Default `--mode` is `generic`, matching the HelixTest CLI. `ferrum` is opt-in.
- The run always passes `--all`. `--only` without `--all` exits 0 and does not run.
- The checksum check uses the archive line in `.sha256`. The file also names the bare binary, which this action does not keep.
- URL inputs set `BEACON_URL`, `WES_URL`, `TES_URL`, `DRS_URL`, `TRS_URL`, `HTSGET_URL`, and `AUTH_URL`. HelixTest v0.1.7 does not read `GATEWAY_BASE`.
- An empty `profile` input does not set `HELIXTEST_PROFILE`. An empty value makes HelixTest look for `profiles/.toml` and exit before any HTTP check.

### Added

- JSON report at `helixtest-report.json` (override with `report-path`) and a step summary of passed, failed, and skipped cases.

Earlier notes kept here: the action does not start servers and is not GA4GH certification. A previous default was v0.1.3, and before that v0.1.2. GHCR auth-on lives in HelixTest against `ferrum:edge`.
