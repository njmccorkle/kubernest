# 0004: Proxmox IaC and deployment boundaries

## Status

Accepted on 2026-12-01 and simplified on 2026-12-03. Infrastructure
implementation is planned.

This decision supersedes ADR 0002's assignment of production VM lifecycle to
Ansible. ADR 0002's k3s version and network assumptions are unverified and must
be re-checked before Proxmox deployment. It does not alter the existing
VirtualBox definitions or preflight floors.

## Context

The owner migrated from ESXi to Proxmox VE and reports version `9.3.1`. The
repository has a Vagrant/VirtualBox rehearsal definition and Ansible
connectivity/preflight tooling, but no implemented Proxmox, k3s, or ArgoCD
deployment.

The first step should be small and working. The owner chose to run everything
locally and defer GitHub-hosted deployment, private-network CI access, and
GitHub settings as code.

## Decision

- Use Pulumi with Python for new Proxmox VM lifecycle and cloud-init, with
  Pulumi Cloud (free tier) holding state. Run Pulumi from the owner's laptop.
- Provision VMs by cloning a cloud-init-enabled image. cloud-init sets only
  initial access and network identity; see
  [cloud-init](../architecture/index.md#cloud-init).
- Use Ansible, run from the laptop, for guest configuration, k3s installation,
  and the initial ArgoCD bootstrap.
- Use ArgoCD for in-cluster configuration after the bootstrap handoff, with
  manual sync initially.
- Use Alpine Linux as the first-pass guest OS for its small footprint. Keep the
  image a single Pulumi/Ansible variable so Ubuntu remains a cheap fallback.
  The existing Ansible preflight requires Ubuntu 24.04 and must be generalised
  when Alpine is implemented.
- The owner creates a Tailscale VM as part of this work. Hosted runners are not
  connected to it for now.
- Keep rehearsal and production on shared definitions, with differences in
  Pulumi configuration, inventories, and values overlays.
- Do not manage existing VMs, the Proxmox host, or TrueNAS. Do not remove or
  redevelop the VirtualBox rehearsal.

Keep the repository safe to be public: no credentials, state, or secrets in Git
(Kubernetes secrets use Sealed Secrets), and public PR checks have no lab or
backend access.

Merging a PR does not authorize infrastructure changes. Confirm the target and
get explicit approval before each live apply.

## Deferred

Add these later only through separately approved tasks: GitHub repository
settings as Pulumi code, GitHub-hosted deployment jobs, Tailscale access for
runners, protected environments and OIDC, TLS CA pinning, least-privilege API
role tuning, and recovery runbooks. The
[original design](../superpowers/specs/2026-12-01-proxmox-architecture-design.md)
describes that fuller approach.

## Consequences

- Fewer moving parts, and a working lab sooner.
- Deployments depend on the laptop and on Pulumi Cloud availability for
  updates; running workloads are unaffected by backend outages.
- Alpine trades some Ansible and k3s prerequisite work for a smaller footprint.
- Pulumi provider compatibility with PVE `9.3.1`, storage, the template, and
  sizing remain to be verified during implementation.

## References

- [Current architecture](../architecture/index.md)
- [Implementation roadmap](../reference/implementation-roadmap.md)
- [Pulumi state and backends](https://www.pulumi.com/docs/iac/concepts/state-and-backends/)
