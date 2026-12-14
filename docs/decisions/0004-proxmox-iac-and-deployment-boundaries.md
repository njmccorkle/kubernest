# 0004: Proxmox IaC and deployment boundaries

## Status

Accepted on 2026-12-01 and simplified on 2026-12-03. Infrastructure
implementation is planned.

This decision supersedes ADR 0002's assignment of production VM lifecycle to
Ansible. ADR 0002's k3s version and network assumptions are unverified and must
be re-checked before Proxmox deployment.

## Context

The owner migrated from ESXi to Proxmox VE and reports version `9.3.1`. The
repository has reusable Ansible connectivity/preflight tooling, but no
implemented Proxmox, k3s, or ArgoCD
deployment. The goal is a small, working first step run locally from the
laptop.

## Decision

- Use Pulumi with Python for new Proxmox VM lifecycle and cloud-init, with
  Pulumi Cloud (free tier) holding state. Run Pulumi from the owner's laptop.
- Provision VMs from a cloud-init-enabled image, imported directly into each
  VM disk (updated during Task 3; no manual template). cloud-init sets only
  initial access and network identity; see
  [cloud-init](../architecture/index.md#cloud-init).
- Use Ansible, run from the laptop, for guest configuration, k3s installation,
  and the initial ArgoCD bootstrap.
- Use ArgoCD for in-cluster configuration after the bootstrap handoff, with
  manual sync initially.
- Use three k3s server nodes with embedded etcd, with application workloads
  running on all three. Start with 2 vCPUs and 4 GiB RAM per VM, subject to
  measured workload usage.
- Use Alpine Linux as the first-pass guest OS for its small footprint. Keep the
  image a single Pulumi/Ansible variable so Ubuntu remains a cheap fallback.
  The existing Ansible preflight requires Ubuntu 24.04 and must be generalised
  when Alpine is implemented.
- Defer Tailscale until a documented remote-access need is approved as a
  separate task.
- Use disposable Proxmox VMs for dev. Keep dev and production on
  shared definitions, with differences in
  Pulumi configuration, inventories, and values overlays.
- Existing VMs, the Proxmox host, and TrueNAS are not managed.

Keep credentials, state, and secrets out of Git. Kubernetes secrets use Sealed
Secrets.

Merging a PR does not authorize infrastructure changes. Confirm the target and
get explicit approval before each live apply.

## Consequences

- Fewer moving parts, and a working lab sooner.
- Updates depend on the laptop and on Pulumi Cloud availability.
- Alpine trades some Ansible and k3s prerequisite work for a smaller footprint.
- Pulumi provider compatibility with PVE `9.3.1`, storage, the template, and
  workload capacity remain to be verified during implementation.

## References

- [Current architecture](../architecture/index.md)
- [Implementation roadmap](../reference/implementation-roadmap.md)
- [Pulumi state and backends](https://www.pulumi.com/docs/iac/concepts/state-and-backends/)
