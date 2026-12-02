# Security checks in verify:all

Pin tool versions in the project or CI setup. Run the checks from the repository
root at the candidate SHA. Fail the gate on a finding, missing tool, missing rules
or scanner error. Record the tool, version and exit status. Keep raw findings
out of shared logs because source lines and scanner diagnostics can include secrets.

- **Gitleaks** — run `gitleaks git --redact=100 .` for repository history and
  `gitleaks dir --redact=100 .` for the candidate tree, outside folders with local
  secrets. Use an explicit trusted Git range in CI if the checkout lacks full history.
- **Semgrep** — run `semgrep scan --config ci/semgrep.yml --error --strict --metrics=off --disable-version-check .`.
  Commit and review the ruleset in the project. Use a fixed local ruleset for CI.
- **OSV-Scanner** — run `osv-scanner scan source --no-resolve -r .` for repository lockfiles.
  Never use a flag that permits package resolution to execute code. For repeatable
  release evidence, restore a dated, checksum-verified offline advisory cache and
  use `--offline --offline-vulnerabilities`. Block if the cache or a required
  ecosystem is unavailable.
  A project without supported dependencies must record the applicability decision.

Wrap the scanner commands so shared CI output contains only the stage name and
exit code. Keep tool stdout and stderr out of shared logs. Diagnose findings in
a trusted local environment without copying matched values. Any exception must
name its owner, scope and expiry.

## Disposable PostgreSQL

Copy [docker-compose.test.yml](docker-compose.test.yml) into the project. Set
`POSTGRES_TEST_IMAGE` to the project's verified `postgres@sha256:…` image for
the production major version. Use a unique Compose project name per run.
Start with `docker compose ... up -d --wait` and run the integration test service
on that Compose network. Use a unique loopback binding only for a host runner.
Apply real migrations and load synthetic fixtures before tests. Set the Compose
`--env-file` to an empty file or a dedicated test inputs file. Use an exit trap
to run `docker compose ... down --volumes --remove-orphans` and preserve the
test exit code. Verify teardown along with the suite. The supplied PostgreSQL
service has no host port or permanent data volume.
