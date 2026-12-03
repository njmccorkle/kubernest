# Kubernest on Proxmox: architecture design

## Status and intent

> **Scope reduced on 2026-12-03.** The owner chose a simpler first step: local
> Pulumi and Ansible runs, no hosted runners or Tailscale CI access, and GitHub
> settings as code deferred. [ADR 0004](../../decisions/0004-proxmox-iac-and-deployment-boundaries.md)
> and the [roadmap](../../reference/implementation-roadmap.md) are authoritative;
> the runner, OIDC, and GitHub-administration design below is deferred history.

Approved on 2026-12-01. This document records design intent, not evidence of
deployed infrastructure. See the [current architecture](../../architecture/index.md)
and [active roadmap](../../reference/implementation-roadmap.md) for implementation
status.

Use one public GitHub repository to create new Proxmox VMs with Pulumi/Python,
configure guests and bootstrap k3s/ArgoCD with Ansible, and manage in-cluster
resources with ArgoCD.

The owner migrated from ESXi to Proxmox VE and reports version `9.3.1`.
Compatibility with the selected Pulumi provider is not yet verified.
Additional physical hosts may come later; physical-host redundancy is not a
requirement for this initial single-host lab.

## Goals

- Repeatable provisioning of new lab VMs with explicit resource ownership.
- Private-network provisioning from GitHub-hosted runners without publishing
  Proxmox or SSH endpoints.
- Isolated public contribution checks and separately approved live changes.
- Laptop bootstrap and recovery without a working Kubernetes cluster.
- GitHub safeguards represented as infrastructure code where providers support
  the required settings.
- Reusable definitions, with environment differences in configuration,
  inventories, and values overlays.

## Non-goals and anti-goals

Do not adopt existing VMs, migrate TrueNAS or existing workloads, reconfigure or
upgrade Proxmox hosts, implement multi-host HA, or remove/redevelop the existing
VirtualBox rehearsal environment.

Avoid unrecorded permanent changes, plaintext secrets in Git, conflicting
configuration owners, and public CI with lab access. Passing CI, approving a
workflow, or merging a PR does not establish that code is safe.

## Approaches and decisions

| Decision | Chosen approach | Alternative and tradeoff |
| --- | --- | --- |
| Repository structure | One public repository | A private promotion repository adds an authorization boundary, but also coordination and another deployment manifest |
| VM IaC | Pulumi with Python | Terraform/HCL offers declarative VM definitions; Python is the owner's choice and adds a language dependency toolchain |
| State | Free Pulumi Cloud | NAS filesystem or S3 DIY state requires operating storage, access controls, backups, and recovery |
| Execution | GitHub-hosted runners over Tailscale | A local runner needs maintenance; plain WireGuard adds VPN endpoint and key management |

Use Pulumi Cloud as a private state backend, not as the deployment execution
platform. GitHub Actions runs the Pulumi CLI. The design assumes the personal
Free plan and does not depend on paid governance or Pulumi-hosted Deployments.

## Ownership

| Component | Owner |
| --- | --- |
| GitHub repository settings | Separate Pulumi/Python project, initially run from the laptop |
| New VM lifecycle, disks, network attachments, and cloud-init | Proxmox Pulumi/Python project |
| Guest OS and Tailscale gateway configuration | Ansible |
| k3s installation and initial ArgoCD bootstrap | Ansible |
| Subsequent in-cluster configuration after bootstrap handoff | ArgoCD |

Pulumi manages only designated new VM resources, not Proxmox-wide networking,
storage, upgrades, or existing VMs. Cloud-init supplies initial access; Ansible
owns ongoing guest configuration.

Keep the existing Ubuntu/k3s direction, but check supported versions before
installation. Preserve environment-neutral Ansible definitions. Future host
placement must use configuration rather than duplicated implementations.
The existing VirtualBox environment remains untouched.

GitHub administration and Proxmox infrastructure use separate projects, stacks,
and credentials. The new gateway has a separate protected bootstrap stack
outside the Kubernetes VM lifecycle. Personal Pulumi Cloud credentials may span
multiple stacks: separate state is not a credential-level security boundary.

## Bootstrap and private networking

Bootstrap a new Linux Tailscale subnet-router VM from the laptop, outside
Kubernetes. After bootstrap, import only that newly created VM into its protected
stack; Ansible manages its guest configuration. This is a deliberate initial
bootstrap exception, with a recorded recovery procedure.

Approved hosted jobs join Tailscale as ephemeral devices. Restrict Tailscale
grants and local firewall rules to required Proxmox API and VM SSH destinations.
Do not grant general LAN access or expose management endpoints publicly.

Verify TLS certificates and SSH host identity. Prefer a dedicated Proxmox API
token scoped to managed resources. If provider operations require wider
permissions, disclose them before approval rather than silently using
administrator credentials.

Gateway recovery runs from the laptop. Neither bootstrap nor recovery may
depend on the Kubernetes cluster it creates.

## Public-repository security

Public `pull_request` checks use disposable GitHub-hosted runners, a read-only
GitHub token, and no infrastructure credentials, Pulumi backend credentials, or
lab network access. Require approval for all outside collaborators' workflow
runs where supported.

Contribution checks cover linting, syntax, and documentation. Credentialed
Pulumi previews run only in trusted jobs: previews execute Python programs and
provider code.

Privileged jobs:

- Execute a reviewed commit from protected `main`.
- Require a protected GitHub environment approval before the job runs, joins
  Tailscale, or receives its environment secrets.
- Restrict environment deployment branches and OIDC trust to the intended
  repository, environment, branch, and event context.
- Allow the solo owner to approve runs they initiated; leave prevention of
  self-review disabled. Disable administrator bypass of deployment protections.
- Do not execute untrusted PR artifacts, saved plans, or contributor-controlled
  executable caches.
- Avoid privileged `pull_request_target` and `workflow_run` patterns that execute
  contributed code.
- Pin and review Actions, providers, Python dependencies, and executable inputs.
- Publish only non-sensitive summaries in public logs and artifacts.

GitHub's public-repository environments, environment secrets, and required
reviewers are part of the chosen design. A visibility or account-plan change
requires reviewing feature availability before relying on those protections.

Initially run GitHub administration from the laptop, with a separate credential
and explicit approval. Import existing repository settings instead of recreating
the repository, protect critical resources against deletion, and document
provider-unsupported settings. Bootstrap necessary safeguards before relying on
them.

Lab jobs must not receive GitHub administrative credentials or store them in
Proxmox stack configuration/state. They must not be able to weaken their own
approval protections.

Merging alone does not approve applying infrastructure. Confirm the target
environment before each approved apply. Initially keep ArgoCD live changes
manual-sync, with explicit approval of the named Application and target context.

These boundaries prevent automatic access from public contributions. They do
not eliminate compromise of the owner's account, malicious approved code or
dependencies, or excessive privileges.

## State, secrets, and recovery

Free Pulumi Cloud stores private state, locking, and history for GitHub,
gateway, and lab stacks. Use protected GitHub environments or secure local
storage for necessary backend/API/SSH credentials.

Mark sensitive Pulumi values as secrets. Ordinary resource metadata is not
automatically secret. Do not publish state, saved plans, sensitive inventory
metadata, keys, or credentials in Git or public artifacts.

Use Sealed Secrets for committed Kubernetes secrets; keep sealing private keys
outside Git.

Keep secure state exports and account recovery information accessible from the
laptop independently of the lab. TrueNAS can hold additional private backups
later but is not a provisioning dependency. The planned move of TrueNAS to bare
metal is outside this scope.

Document gateway rebuild, state restore/import, and reconciliation after partial
failure. Do not blindly recreate resources when state is lost.

A hosted-backend outage blocks infrastructure updates, not running workloads.
Migration to a DIY backend remains possible.

## Repository organization

| Location | Planned content |
| --- | --- |
| `infra/github/` | GitHub administration project |
| `infra/proxmox/` | Gateway and lab VM infrastructure |
| `ansible/` | Shared roles/playbooks and environment inventories |
| `apps/`, `platform/`, `workloads/` | ArgoCD Applications and cluster definitions |
| `.github/workflows/` | Isolated CI and gated deployment |
| `docs/` | Current architecture, decisions, runbooks, and historical design |

Create useful content, not placeholders. Do not remove existing files just to
match the layout. Keep current architecture separate from historical design,
and label planned work until it is implemented.

## Separately approved roadmap

1. Record this design, architecture decisions, ownership rules, and roadmap.
2. Perform read-only provider/environment discovery and compatibility planning.
3. Bootstrap/import GitHub safeguards from the laptop, with apply approval.
4. Bootstrap the gateway, import only its new VM, and verify restricted access.
5. Provision and validate one disposable new VM, then approved targeted cleanup.
6. Implement shared guest preparation and k3s/ArgoCD bootstrap for new lab VMs.
7. Exercise recovery/security boundaries and finish operational documentation.

See the [active roadmap](../../reference/implementation-roadmap.md) for approval
and completion status. Listing later tasks does not authorize starting them.

## Decisions reserved for later discovery

Task 2 must verify the Pulumi provider against Proxmox VE `9.3.1` and collect API
endpoint/TLS, node/storage/bridge/IP details, VM IDs, image/template requirements,
and available capacity. It must establish gateway and initial Kubernetes VM
sizing, supported pinned versions, required permissions, GitHub provider support
and solo-owner approval behavior, and Tailscale bootstrap/account constraints.

The implementer may select supported pins and exact directory details within
approved scope. They may not expand resource ownership, remove existing
environments, expose services, change unresolved platform ownership, or bypass
apply approval.

## Approval boundary

Architecture approval covers the choices and boundaries in this document.
Task 1's documentation implementation plan has separate approval. Each later
task requires its own approval; configuration edits do not approve deployment.
