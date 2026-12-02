# 0004: Proxmox IaC and deployment boundaries

## Status

Accepted on 2026-12-01. Infrastructure implementation is planned.

This decision supersedes ADR 0002's assignment of production VM lifecycle to
Ansible. Its old version and production-network assumptions require discovery
before Proxmox deployment. It does not alter existing VirtualBox definitions,
preflight floors, or select new cluster networking or Traefik ownership.

## Context

The owner migrated from ESXi to Proxmox VE and reports version `9.3.1`.
The repository has a Vagrant/VirtualBox rehearsal definition and Ansible
connectivity/preflight tooling, but no implemented k3s or ArgoCD deployment.

The new architecture needs VM provisioning before guest configuration, GitHub
settings represented as code, and controlled access from public CI to private
infrastructure. The owner selected one public repository, Pulumi with Python,
and Free Pulumi Cloud state. Single-host operation and laptop recovery are
acceptable; existing VMs and TrueNAS remain outside management scope.

## Decision

Use separate Pulumi/Python projects for GitHub administration and new Proxmox
VM infrastructure, with separate state and credentials. Use private Free
Pulumi Cloud state; GitHub Actions executes the CLI rather than Pulumi-hosted
Deployments.

Pulumi owns designated new VM lifecycle and cloud-init. Ansible owns ongoing
guest configuration, k3s installation, and initial ArgoCD bootstrap. ArgoCD owns
subsequent in-cluster configuration after the bootstrap handoff. Keep definitions
shared across environments, with differences in configuration and overlays.

Use GitHub-hosted deployment runners with ephemeral Tailscale access through a
new subnet-router VM outside Kubernetes. Bootstrap that VM from the laptop,
then import only it into a separate deletion-protected bootstrap stack. Restrict
network grants/firewalls to required management destinations.

Public contribution checks have no infrastructure/backend credentials or lab
access. Privileged jobs execute a reviewed protected-`main` commit and require
environment approval before network access or secret availability. Use selected
deployment branches, restricted OIDC identities, and no administrator bypass.
Permit solo-owner self-approval. Do not execute public PR artifacts or
contributor-controlled executable caches in privileged jobs.

Initially run GitHub administration only from the laptop, importing existing
settings and protecting critical resources against deletion. Lab jobs never
receive GitHub administrative credentials. Document settings unsupported by the
provider instead of claiming full coverage.

Keep ArgoCD live changes manual-sync initially. Merging a PR alone does not
approve any infrastructure application. Confirm the target before applying.

Do not manage existing VMs, Proxmox host/global configuration, or TrueNAS. Do not
remove/redevelop VirtualBox rehearsal or add multi-host HA. Workload migration
and later-host expansion require separate approval.

## Consequences

- One repository reduces promotion/coordination overhead, but requires a strict
  separation between public checks and deployment authority.
- Python is the selected IaC language and adds a dependency toolchain.
- Hosted runners avoid local CI runner maintenance; provisioning depends on
  GitHub, Tailscale, internet connectivity, and the gateway.
- Managed state avoids a NAS service dependency but adds a hosted account.
  Personal backend credentials may span stacks; separate stacks alone do not
  isolate privileges.
- State and secret backups must be private and accessible for laptop recovery.
  Marked Pulumi secrets are encrypted, but ordinary metadata is not secret.
- Approval cannot make malicious approved code safe. Restrict credentials and
  destinations, review executable dependencies, and protect account access.
- Provider compatibility with `9.3.1`, exact permissions, network inputs,
  templates, and sizing remain unverified until separately approved discovery.

## References

- [Current architecture](../architecture/index.md)
- [Approved design](../superpowers/specs/2026-12-01-proxmox-architecture-design.md)
- [Active implementation roadmap](../reference/implementation-roadmap.md)
- [GitHub deployment environments](https://docs.github.com/en/actions/reference/workflows-and-actions/deployments-and-environments)
- [GitHub workflow security](https://docs.github.com/en/actions/reference/security/secure-use)
- [Tailscale GitHub Action](https://tailscale.com/docs/integrations/github/github-action)
- [Pulumi state and backends](https://www.pulumi.com/docs/iac/concepts/state-and-backends/)
