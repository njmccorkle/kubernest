# Architecture

## Current repository

The repository contains a MkDocs documentation site, a CI workflow for
conditional documentation builds and PR-title validation, and a separate release
workflow for version tagging on `main`. CI provides a `Required checks pass` job
that verifies applicable checks and can be required in repository rules.
The workflows do not deploy infrastructure or the documentation site.

The Vagrant/VirtualBox definition and Ansible connectivity/preflight tooling
for the three-node rehearsal environment are implemented. Historical checks do
not establish current VM health. Pulumi, Proxmox provisioning, the Tailscale
gateway, hosted deployment jobs, k3s, and ArgoCD are not implemented.

## Approved architecture, planned implementation

Use one public GitHub repository, with Pulumi/Python for new Proxmox VMs and
GitHub settings, Ansible for guest configuration and initial cluster bootstrap,
and ArgoCD for subsequent in-cluster configuration.

| Layer | Planned ownership |
| --- | --- |
| GitHub administration | Separate Pulumi/Python project, initially run from the laptop |
| New VM lifecycle | Pulumi/Python; designated VM IDs, disks, network attachments, and cloud-init |
| Guest configuration | Ansible; cloud-init supplies initial access only |
| Cluster bootstrap | Ansible installs k3s and initially bootstraps ArgoCD |
| In-cluster reconciliation | ArgoCD after bootstrap handoff; live changes start with manual sync |
| State | Private Free Pulumi Cloud state, separate from deployment execution |

The diagram shows planned ownership and trust boundaries, not existing
connections:

```mermaid
flowchart TB
    Repo["Public GitHub repository"] --> Checks["Isolated hosted PR checks<br/>No lab access or credentials"]
    Repo --> Approval["Reviewed main commit<br/>Environment approval"]
    Approval --> Runner["Privileged hosted job<br/>Ephemeral Tailscale identity"]
    Runner --> Gateway["Protected subnet-router VM<br/>Outside Kubernetes"]
    Gateway --> Pulumi["Pulumi/Python<br/>New VM lifecycle"]
    Pulumi --> VMs["New lab VMs"]
    Gateway --> Ansible["Ansible<br/>Guest configuration and bootstrap"]
    Ansible --> VMs
    Ansible --> Argo["ArgoCD<br/>Approved manual sync"]
    Repo --> Argo
    Argo --> Resources["In-cluster resources"]
    Laptop["Owner laptop<br/>Explicit approval and recovery"] --> GitHubIaC["Pulumi/Python<br/>GitHub administration"]
    Laptop --> Gateway
    GitHubIaC --> Settings["Repository safeguards"]
    GitHubIaC --> State["Private Pulumi Cloud state"]
    Pulumi --> State
```

See [ADR 0004](../decisions/0004-proxmox-iac-and-deployment-boundaries.md) for
the accepted decision and
[the active roadmap](../reference/implementation-roadmap.md) for task status.

## Bootstrap and resource scope

Bootstrap a new Tailscale subnet-router VM from the laptop, then import only
that new VM into a separate deletion-protected bootstrap stack. Keep it outside
Kubernetes and separate from the lab VM lifecycle. Ansible manages its guest
configuration.

Hosted jobs use ephemeral Tailscale identities and restricted grants/firewalls
to reach only necessary Proxmox API and VM SSH destinations. Verify TLS and SSH
host identity; do not publish management endpoints or grant general LAN access.

Existing VMs, TrueNAS, Proxmox host configuration, and VirtualBox rehearsal stay
untouched. Physical-host redundancy is not required initially. Proxmox VE
`9.3.1` is owner-reported; provider support, permissions, network/storage inputs,
templates, and sizing await separately approved discovery.

Rehearsal and production share definitions, with differences in Pulumi
configuration, inventories, and values overlays. The
[existing rehearsal setup](../getting-started/index.md#rehearsal-vms) remains
available without becoming a required production dependency.

## Deployment authority

Public PR checks have a read-only token, no infrastructure or state credentials,
and no Tailscale/lab access. Credentialed Pulumi previews run only in trusted
jobs because Python/provider code executes during preview.

Privileged jobs run a reviewed protected-`main` commit and require environment
approval before the job runs, joins Tailscale, or receives environment secrets.
Restrict deployment branches and OIDC trust to the intended repository,
environment, branch, and event context. Permit solo-owner self-approval and
disable administrator bypass.

Do not execute untrusted PR artifacts or contributor-controlled executable
caches in privileged jobs. Pin and review executable dependencies. Approval
cannot make malicious approved code safe; limit credentials and destinations.

Run GitHub administration only from the laptop initially. Lab jobs never
receive credentials that can weaken repository protections. Provider support
for selected settings and initial bootstrap safeguards require discovery.

Merging a PR alone does not authorize infrastructure application. Confirm the
target before each approved live change. ArgoCD starts with manual sync and
explicit approval of the named Application/context.

## State and recovery

Free Pulumi Cloud stores private state and coordinates updates; GitHub Actions
runs the CLI. Separate GitHub, gateway, and lab stacks do not alone isolate
personal backend credentials.

Keep necessary credentials in protected environments or secure local storage.
Marked Pulumi secrets are encrypted; ordinary state metadata is not
automatically secret. State, saved plans, sensitive logs, and recovery keys must
not become public Git files or artifacts. Kubernetes committed secrets use
Sealed Secrets, with sealing private keys outside Git.

Keep secure exports and account recovery information accessible from the laptop
independently of the lab. TrueNAS can hold additional private backups later,
but is not a provisioning dependency. Gateway/state recovery and partial-update
reconciliation need runbooks before operational use.

Hosted-backend failure blocks infrastructure updates, not running workloads.
Existing workload migration, TrueNAS migration, and future-host expansion need
separate approval.

## Historical cluster decisions

[ADR 0002](../decisions/0002-cluster-bootstrap-and-networking.md) records the
earlier k3s pin, API DNS, MetalLB, and k3s-managed Traefik decisions. The new
architecture supersedes its production VM lifecycle assignment to Ansible.
Do not treat its old version or network values as verified Proxmox deployment
inputs. This documentation task selects no replacement version, API address,
service pool, or Traefik owner.

The [approved design](../superpowers/specs/2026-12-01-proxmox-architecture-design.md)
records the complete scope and alternatives. The
[initial cluster design](../superpowers/specs/2026-11-25-kubernest-design.md) and
[VirtualBox design](../superpowers/specs/2026-11-26-virtualbox-vm-setup-design.md)
remain historical references.
