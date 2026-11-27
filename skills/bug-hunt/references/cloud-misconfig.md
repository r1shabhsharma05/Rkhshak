# Cloud Misconfig — storage/IAM, Kubernetes/Docker, CI/CD, TLS/DNS

## Cloud storage and IAM

- Public storage buckets: anonymous read (list / get object), public write (put object, put ACL). Prove by reading a file as an anonymous user — a bucket that lists its own name but no objects is not a finding.
- Permissive bucket policies, exposed origin servers behind a CDN, public function URLs, publicly reachable databases and snapshots.
- Over-permissive IAM roles, long-lived keys in code or logs, metadata-service access (see SSRF in `injection.md` — the cloud metadata address is the prize, the SSRF is the route).
- Missing encryption, missing logging, missing backups: hygiene in a bounty context, findings in a red-team or audit context — mode decides (see `router-pick-playbook.md`).

## Kubernetes and Docker

- API server anonymous access, kubelet exec endpoint, etcd unauthenticated, dashboard skip-login, RBAC misconfig, service-account token abuse, exposed Docker socket. Each is proven by the action it enables (read a secret, exec in a pod) — an open port alone is a hypothesis.
- Container escape is out of scope for this skill unless the owner explicitly approved it — flag it, do not attempt it.

## CI/CD pipelines

- Workflow injection: user-controlled input interpolated into a shell step (`${{ }}` into `run:`), `pull_request_target` workflows running attacker code with a privileged token, self-hosted runner poisoning, OIDC trust-policy abuse, Jenkins script-console access and known CVEs. Prove with a workflow run that executes a marker step and logs it — never exfiltrate a real token, never push to a real branch without the owner's word.
- Secrets in pipeline logs and artifacts: a secret printed in a log is a leak only if the log is readable by someone who should not have it — check the audience before claiming it.

## TLS / network / DNS

- Missing HSTS (downgrade attack), weak cipher suites, expired or invalid certificates, mTLS bypass where mTLS is the control.
- Missing SPF / DKIM / DMARC: email spoofing is proven by a spoofed message that passes authentication, not by a missing DNS record alone.
- DNS zone transfer (AXFR), dangling CNAME records — see `recon-pipeline.md` for takeover proof.
- Information disclosure via NTLM/Negotiate challenges on internet-reachable enterprise servers: an anonymous challenge response leaks internal domain, host, and forest names. It is reconnaissance value, not a vulnerability by itself — report what it enables, not the leak alone.
