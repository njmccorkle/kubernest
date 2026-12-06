# Architecture

## Current repository

The repository contains a MkDocs documentation site, a CI workflow for
conditional documentation builds and PR-title validation, and a release workflow
for version tagging on `main`. The workflows do not deploy infrastructure.

The reusable Ansible connectivity/preflight playbooks are implemented. A
Pulumi project in `pulumi/` defines one disposable Alpine VM; its first live
apply is pending approval (see the
[runbook](../runbooks/pulumi-vm-provisioning.md)). The VM disk imports the
uploaded cloud image directly instead of cloning a template. k3s on Alpine and
ArgoCD are planned and not implemented.

## Planned architecture

Everything runs locally from the owner's laptop for now.

The initial cluster uses three Alpine k3s server nodes with embedded etcd.
All three also run application workloads. Start with 2 vCPUs and 4 GiB RAM
per VM, allocating 12 GiB RAM across the cluster; adjust sizing based on
measured workload usage.

Use disposable Proxmox VMs for rehearsal, with the same Pulumi and Ansible
definitions as production and environment-specific configuration.

| Layer | Ownership |
| --- | --- |
| New VM lifecycle | Pulumi/Python with Pulumi Cloud state; VM IDs, disks, networking, cloud-init |
| Guest configuration | Ansible; cloud-init supplies initial access only |
| Cluster bootstrap | Ansible installs k3s on Alpine and the initial ArgoCD |
| In-cluster reconciliation | ArgoCD after the bootstrap handoff; manual sync initially |
| Tailscale | Owner-created VM |

```mermaid
flowchart LR
    Laptop["Owner laptop"] --> Pulumi["Pulumi/Python"]
    Pulumi --> State["Pulumi Cloud state"]
    Pulumi --> VMs["New Alpine VMs on Proxmox"]
    Laptop --> Ansible["Ansible"]
    Ansible --> VMs
    Ansible --> Argo["ArgoCD bootstrap"]
    Repo["GitHub repository"] --> Argo
    Argo --> Resources["In-cluster resources"]
```

See [ADR 0004](../decisions/0004-proxmox-iac-and-deployment-boundaries.md) and
the [roadmap](../reference/implementation-roadmap.md).

## cloud-init

New VMs clone a generic Alpine cloud image. [cloud-init](https://cloudinit.readthedocs.io/)
runs once on first boot and reads settings from a small virtual drive that
Proxmox attaches. Pulumi supplies the per-VM values: hostname, user, SSH public
key, and static IP, gateway, and DNS. The VM then comes up reachable so Ansible
can connect immediately, without console login or an ISO install.

cloud-init only provides initial access. Ansible owns all ongoing guest
configuration.

## Known inputs

Owner-reported and unverified against the live system:

- Proxmox VE `9.3.1`, node `pve`, API endpoint `pve.mccorkle.co:8006`
  (10.1.1.101), bridge `vmbr0`.
- Prod network 10.1.1.0/24, gateway 10.1.1.1, DHCP 10.1.1.101-245, managed by
  OPNsense. Addresses 10.1.1.2-100 and 246-254 are free for static VMs.
- Host: 8 logical CPUs, about 15 GB spare RAM and 500 GB spare disk. Storage
  and template choices are made during Task 3.
- The Proxmox cluster CA is not trusted by the laptop by default. Trust it
  explicitly; do not disable TLS verification.
- Provider: `pulumi-proxmoxve` 8.x (bpg provider), which targets PVE 9.x. Use
  a dedicated Proxmox user and API token rather than root.
- k3s and Alpine versions are chosen and verified at implementation time.
  ADR 0002's values are old.

## Secrets and state

Pulumi Cloud stores private state; marked Pulumi secrets are encrypted but
ordinary metadata is not. Keep state exports, tokens, and keys out of Git.
Kubernetes secrets committed to Git use Sealed Secrets, with private keys
outside Git.

## Historical cluster decisions

[ADR 0002](../decisions/0002-cluster-bootstrap-and-networking.md) records earlier
k3s, API DNS, MetalLB, and Traefik decisions. Its VM lifecycle assignment is
superseded; its versions and addresses are not verified inputs.
